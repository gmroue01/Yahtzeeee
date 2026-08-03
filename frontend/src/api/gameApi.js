const BASE = "/api/game";

class ApiError extends Error {
  constructor(message, status) {
    super(message);
    this.status = status;
  }
}

async function request(path, options) {
  const res = await fetch(`${BASE}${path}`, {
    headers: { "Content-Type": "application/json" },
    ...options,
  });

  if (!res.ok) {
    let message = `Erreur ${res.status}`;
    try {
      const body = await res.json();
      message = body.detail || message;
    } catch {
      // response had no JSON body — keep the generic message
    }
    throw new ApiError(message, res.status);
  }

  if (res.status === 204) return null;
  return res.json();
}

export function newGame(seed) {
  return request("/new", {
    method: "POST",
    body: JSON.stringify(seed != null ? { seed } : {}),
  });
}

export function getState(sessionId) {
  return request(`/${sessionId}/state`);
}

export function rollDice(sessionId) {
  return request(`/${sessionId}/roll`, { method: "POST" });
}

export function toggleKeep(sessionId, dieIndex, kept) {
  return request(`/${sessionId}/keep`, {
    method: "POST",
    body: JSON.stringify({ die_index: dieIndex, kept }),
  });
}

export function submitFigure(sessionId, figure) {
  return request(`/${sessionId}/submit`, {
    method: "POST",
    body: JSON.stringify({ figure }),
  });
}

export function endGame(sessionId) {
  return request(`/${sessionId}`, { method: "DELETE" });
}

export { ApiError };
