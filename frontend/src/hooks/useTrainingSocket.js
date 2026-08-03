import { useEffect, useRef, useState } from "react";

const MAX_METRICS = 500;
const MAX_LOG = 50;

const EMPTY_LIVE_GAME = {
  episode: null,
  turn: null,
  dice: [0, 0, 0, 0, 0],
  kept: [false, false, false, false, false],
  grid: {},
  totalScore: 0,
};

// Consumes the training-events contract described in the project plan:
// GET /training/history (metrics backlog) + WS /ws/training (live events),
// fed by whatever training process the backend owner hooks up to
// POST /training/ingest. Reconnects with backoff if the socket drops.
export function useTrainingSocket() {
  const [connected, setConnected] = useState(false);
  const [liveGame, setLiveGame] = useState(EMPTY_LIVE_GAME);
  const [metricsHistory, setMetricsHistory] = useState([]);
  const [log, setLog] = useState([]);

  const wsRef = useRef(null);
  const retryDelay = useRef(1000);

  useEffect(() => {
    let cancelled = false;

    fetch("/training/history")
      .then((r) => (r.ok ? r.json() : []))
      .then((history) => {
        if (!cancelled && Array.isArray(history)) {
          setMetricsHistory(history.slice(-MAX_METRICS));
        }
      })
      .catch(() => {});

    function pushLog(id, text) {
      setLog((prev) => [{ id, text }, ...prev].slice(0, MAX_LOG));
    }

    function handleEvent(evt) {
      switch (evt.type) {
        case "dice_roll":
          setLiveGame((prev) => ({
            ...prev,
            episode: evt.episode,
            turn: evt.turn,
            dice: evt.dice,
            kept: evt.kept,
          }));
          pushLog(
            `${evt.episode}-${evt.turn}-${evt.roll_number}-roll`,
            `Épisode ${evt.episode} · tour ${evt.turn} · lancer ${evt.roll_number} : ${evt.dice.join(", ")}`,
          );
          break;

        case "figure_chosen":
          setLiveGame((prev) => ({
            ...prev,
            episode: evt.episode,
            turn: evt.turn,
            grid: evt.grid_snapshot,
            totalScore: evt.total_score,
          }));
          pushLog(
            `${evt.episode}-${evt.turn}-figure`,
            `Épisode ${evt.episode} · choisit ${evt.figure} (+${evt.score_gained} pts)`,
          );
          break;

        case "episode_end":
          pushLog(`${evt.episode}-end`, `Épisode ${evt.episode} terminé — score final ${evt.final_score}`);
          setLiveGame(EMPTY_LIVE_GAME);
          break;

        case "metrics":
          setMetricsHistory((prev) => [...prev, evt].slice(-MAX_METRICS));
          break;

        default:
          break;
      }
    }

    function connect() {
      if (cancelled) return;
      const protocol = location.protocol === "https:" ? "wss:" : "ws:";
      const ws = new WebSocket(`${protocol}//${location.host}/ws/training`);
      wsRef.current = ws;

      ws.onopen = () => {
        setConnected(true);
        retryDelay.current = 1000;
      };

      ws.onclose = () => {
        setConnected(false);
        if (!cancelled) {
          setTimeout(connect, retryDelay.current);
          retryDelay.current = Math.min(retryDelay.current * 2, 15000);
        }
      };

      ws.onerror = () => ws.close();

      ws.onmessage = (event) => {
        try {
          handleEvent(JSON.parse(event.data));
        } catch {
          // ignore malformed frames
        }
      };
    }

    connect();
    return () => {
      cancelled = true;
      wsRef.current?.close();
    };
  }, []);

  return { connected, liveGame, metricsHistory, log };
}
