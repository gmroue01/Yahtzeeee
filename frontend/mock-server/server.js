// Throwaway local mock of the FastAPI backend contract described in the
// project plan, used only to develop/verify the frontend UI in a browser
// before the real backend (owned separately) exists. Not shipped, not
// imported by any frontend source file, and duplicates the Yahtzee rules
// on purpose since it's disposable dev tooling, not the app itself.
import http from "node:http";
import crypto from "node:crypto";
import { WebSocketServer } from "ws";

const CHOICES = [
  "aces", "twos", "threes", "fours", "fives", "sixes",
  "3 of a kind", "4 of a kind", "full house",
  "small straight", "large straight", "yahtzee", "chance",
];
const MAX_ROLLS = 3;
const UPPER_BONUS_THRESHOLD = 63;
const UPPER_BONUS_POINTS = 35;

const games = new Map();

function rollDie() {
  return 1 + Math.floor(Math.random() * 6);
}

function valueOccurrence(dice) {
  return [1, 2, 3, 4, 5, 6].map((face) => dice.filter((d) => d === face).length);
}

function isSmallStraight(dice) {
  const set = new Set(dice);
  return [[1, 2, 3, 4], [2, 3, 4, 5], [3, 4, 5, 6]].some((s) => s.every((v) => set.has(v)));
}

function isLargeStraight(dice) {
  const set = new Set(dice);
  return [[1, 2, 3, 4, 5], [2, 3, 4, 5, 6]].some((s) => s.every((v) => set.has(v)));
}

function isValidFigure(figure, dice, occ) {
  switch (figure) {
    case "aces": return occ[0] > 0;
    case "twos": return occ[1] > 0;
    case "threes": return occ[2] > 0;
    case "fours": return occ[3] > 0;
    case "fives": return occ[4] > 0;
    case "sixes": return occ[5] > 0;
    case "3 of a kind": return occ.some((c) => c >= 3);
    case "4 of a kind": return occ.some((c) => c >= 4);
    case "full house": return occ.includes(3) && occ.includes(2);
    case "small straight": return isSmallStraight(dice);
    case "large straight": return isLargeStraight(dice);
    case "yahtzee": return occ.includes(5);
    case "chance": return true;
    default: return false;
  }
}

function scoreFigure(figure, dice, occ) {
  switch (figure) {
    case "3 of a kind": case "4 of a kind": case "chance":
      return dice.reduce((a, b) => a + b, 0);
    case "full house": return 25;
    case "small straight": return 30;
    case "large straight": return 40;
    case "yahtzee": return 50;
    case "aces": return occ[0] * 1;
    case "twos": return occ[1] * 2;
    case "threes": return occ[2] * 3;
    case "fours": return occ[3] * 4;
    case "fives": return occ[4] * 5;
    case "sixes": return occ[5] * 6;
    default: return 0;
  }
}

function freshGame() {
  return {
    session_id: crypto.randomUUID(),
    dice: [0, 0, 0, 0, 0],
    kept: [false, false, false, false, false],
    rolls_left: MAX_ROLLS,
    grid: Object.fromEntries(CHOICES.map((c) => [c, null])),
  };
}

function toResponse(game) {
  const dice = game.dice;
  const hasRolled = dice.some((v) => v > 0);
  const occ = hasRolled ? valueOccurrence(dice) : [0, 0, 0, 0, 0, 0];

  const valid_figures = {};
  const potential_scores = {};
  for (const figure of CHOICES) {
    valid_figures[figure] = hasRolled ? isValidFigure(figure, dice, occ) : false;
    potential_scores[figure] = hasRolled ? scoreFigure(figure, dice, occ) : null;
  }

  const upperKeys = ["aces", "twos", "threes", "fours", "fives", "sixes"];
  const lowerKeys = CHOICES.filter((c) => !upperKeys.includes(c));
  const upper_total = upperKeys.reduce((sum, k) => sum + (game.grid[k] ?? 0), 0);
  const upper_bonus = upper_total >= UPPER_BONUS_THRESHOLD ? UPPER_BONUS_POINTS : 0;
  const lower_total = lowerKeys.reduce((sum, k) => sum + (game.grid[k] ?? 0), 0);
  const total_score = upper_total + upper_bonus + lower_total;
  const turn = CHOICES.filter((k) => game.grid[k] != null).length;
  const game_over = turn >= CHOICES.length;

  return {
    session_id: game.session_id,
    dice: game.dice,
    kept: game.kept,
    rolls_left: game.rolls_left,
    turn,
    valid_figures,
    potential_scores,
    grid: game.grid,
    upper_total,
    upper_bonus,
    lower_total,
    total_score,
    game_over,
  };
}

function sendJson(res, status, body) {
  const data = JSON.stringify(body);
  res.writeHead(status, {
    "Content-Type": "application/json",
    "Access-Control-Allow-Origin": "*",
  });
  res.end(data);
}

function readBody(req) {
  return new Promise((resolve) => {
    let raw = "";
    req.on("data", (chunk) => (raw += chunk));
    req.on("end", () => {
      try {
        resolve(raw ? JSON.parse(raw) : {});
      } catch {
        resolve({});
      }
    });
  });
}

const server = http.createServer(async (req, res) => {
  const url = new URL(req.url, "http://localhost");
  const parts = url.pathname.split("/").filter(Boolean); // ["api","game", ...]

  if (req.method === "OPTIONS") {
    res.writeHead(204, {
      "Access-Control-Allow-Origin": "*",
      "Access-Control-Allow-Methods": "GET,POST,DELETE,OPTIONS",
      "Access-Control-Allow-Headers": "Content-Type",
    });
    return res.end();
  }

  if (url.pathname === "/health") {
    return sendJson(res, 200, { status: "ok", mock: true });
  }

  if (url.pathname === "/training/history" && req.method === "GET") {
    return sendJson(res, 200, metricsHistory);
  }

  if (parts[0] !== "api" || parts[1] !== "game") {
    return sendJson(res, 404, { detail: "Not found" });
  }

  if (parts.length === 3 && parts[2] === "new" && req.method === "POST") {
    const game = freshGame();
    games.set(game.session_id, game);
    return sendJson(res, 200, toResponse(game));
  }

  const sessionId = parts[2];
  const game = games.get(sessionId);
  if (!game) return sendJson(res, 404, { detail: "Session inconnue" });

  if (parts.length === 4 && parts[3] === "state" && req.method === "GET") {
    return sendJson(res, 200, toResponse(game));
  }

  if (parts.length === 4 && parts[3] === "roll" && req.method === "POST") {
    if (game.rolls_left <= 0) return sendJson(res, 400, { detail: "Plus de lancers disponibles" });
    game.dice = game.dice.map((v, i) => (game.kept[i] ? v : rollDie()));
    game.rolls_left -= 1;
    return sendJson(res, 200, toResponse(game));
  }

  if (parts.length === 4 && parts[3] === "keep" && req.method === "POST") {
    const body = await readBody(req);
    if (typeof body.die_index === "number") {
      game.kept[body.die_index] = !!body.kept;
    }
    return sendJson(res, 200, toResponse(game));
  }

  if (parts.length === 4 && parts[3] === "submit" && req.method === "POST") {
    const body = await readBody(req);
    const figure = body.figure;
    if (!CHOICES.includes(figure)) return sendJson(res, 400, { detail: "Figure inconnue" });
    if (game.grid[figure] != null) return sendJson(res, 400, { detail: "Figure déjà utilisée" });
    const occ = valueOccurrence(game.dice);
    game.grid[figure] = scoreFigure(figure, game.dice, occ);
    game.dice = [0, 0, 0, 0, 0];
    game.kept = [false, false, false, false, false];
    game.rolls_left = MAX_ROLLS;
    return sendJson(res, 200, toResponse(game));
  }

  if (parts.length === 3 && req.method === "DELETE") {
    games.delete(sessionId);
    res.writeHead(204);
    return res.end();
  }

  return sendJson(res, 404, { detail: "Not found" });
});

// --- Fake training feed, mirroring the /ws/training + /training/history contract ---

const metricsHistory = [];
const wss = new WebSocketServer({ server, path: "/ws/training" });

function broadcast(event) {
  const data = JSON.stringify(event);
  for (const client of wss.clients) {
    if (client.readyState === client.OPEN) client.send(data);
  }
}

let episode = 0;
let fakeGrid = {};
let fakeDice = [0, 0, 0, 0, 0];
let fakeScore = 0;
let remainingCategories = [...CHOICES];

function tickFakeTraining() {
  if (remainingCategories.length === 0) {
    const finalScore = fakeScore;
    broadcast({ type: "episode_end", episode, final_score: finalScore, won: finalScore > 200, ts: Date.now() / 1000 });

    episode += 1;
    fakeGrid = {};
    fakeScore = 0;
    remainingCategories = [...CHOICES];

    const winrate = Math.min(95, 20 + episode * 1.5 + Math.random() * 10);
    metricsHistory.push({
      type: "metrics",
      episode,
      reward: Math.random() * 2 - 0.5,
      avg_reward_last_100: 0.3 + episode * 0.01,
      winrate,
      avg_score: 60 + episode * 0.8 + Math.random() * 15,
      ts: Date.now() / 1000,
    });
    if (metricsHistory.length > 500) metricsHistory.shift();
    broadcast(metricsHistory[metricsHistory.length - 1]);
    return;
  }

  fakeDice = fakeDice.map(rollDie);
  const occ = valueOccurrence(fakeDice);
  broadcast({
    type: "dice_roll",
    episode,
    turn: CHOICES.length - remainingCategories.length,
    roll_number: 1 + Math.floor(Math.random() * 3),
    dice: fakeDice,
    kept: [false, false, false, false, false],
    ts: Date.now() / 1000,
  });

  const figureIndex = Math.floor(Math.random() * remainingCategories.length);
  const figure = remainingCategories.splice(figureIndex, 1)[0];
  const gained = scoreFigure(figure, fakeDice, occ);
  fakeGrid[figure] = gained;
  fakeScore += gained;

  setTimeout(() => {
    broadcast({
      type: "figure_chosen",
      episode,
      turn: CHOICES.length - remainingCategories.length,
      figure,
      score_gained: gained,
      grid_snapshot: { ...fakeGrid },
      total_score: fakeScore,
      ts: Date.now() / 1000,
    });
  }, 500);
}

setInterval(tickFakeTraining, 1200);

const PORT = 8000;
server.listen(PORT, () => {
  console.log(`Mock backend listening on http://localhost:${PORT}`);
});
