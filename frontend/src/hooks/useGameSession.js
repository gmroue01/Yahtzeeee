import { useCallback, useEffect, useRef, useState } from "react";
import * as gameApi from "../api/gameApi";

const STORAGE_KEY = "yahtzee.sessionId";

export function useGameSession() {
  const [state, setState] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const initialized = useRef(false);

  const startNewGame = useCallback(async () => {
    setLoading(true);
    setError(null);
    try {
      const next = await gameApi.newGame();
      localStorage.setItem(STORAGE_KEY, next.session_id);
      setState(next);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    if (initialized.current) return;
    initialized.current = true;

    const existingId = localStorage.getItem(STORAGE_KEY);
    if (!existingId) {
      startNewGame();
      return;
    }

    setLoading(true);
    gameApi
      .getState(existingId)
      .then(setState)
      .catch(() => startNewGame())
      .finally(() => setLoading(false));
  }, [startNewGame]);

  const runAction = useCallback(
    async (action) => {
      if (!state) return;
      setError(null);
      try {
        const next = await action(state.session_id);
        setState(next);
      } catch (err) {
        setError(err.message);
      }
    },
    [state],
  );

  const roll = useCallback(() => runAction(gameApi.rollDice), [runAction]);

  const toggleKeep = useCallback(
    (dieIndex) => {
      if (!state) return;
      const nextKept = !state.kept[dieIndex];
      runAction((sessionId) => gameApi.toggleKeep(sessionId, dieIndex, nextKept));
    },
    [state, runAction],
  );

  const submit = useCallback(
    (figure) => runAction((sessionId) => gameApi.submitFigure(sessionId, figure)),
    [runAction],
  );

  const clearError = useCallback(() => setError(null), []);

  return { state, loading, error, roll, toggleKeep, submit, startNewGame, clearError };
}
