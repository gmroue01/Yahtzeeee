import { useState } from "react";
import { useGameSession } from "../hooks/useGameSession";
import DiceBoard from "../components/dice/DiceBoard";
import ScoreSheet from "../components/scoresheet/ScoreSheet";
import RollsLeftIndicator from "../components/controls/RollsLeftIndicator";
import Button from "../components/controls/Button";
import Toast from "../components/common/Toast";
import { CATEGORIES } from "../constants/categories";
import "./PlayPage.css";

const ROLL_ANIMATION_MS = 550;

export default function PlayPage() {
  const { state, loading, error, roll, toggleKeep, submit, startNewGame, clearError } =
    useGameSession();
  const [selectedFigure, setSelectedFigure] = useState(null);
  const [isRolling, setIsRolling] = useState(false);
  const [isSubmitting, setIsSubmitting] = useState(false);

  if (loading && !state) {
    return <div className="play-page__loading">Préparation de la table…</div>;
  }

  if (!state) {
    return (
      <div className="play-page__loading">
        Impossible de joindre le serveur de jeu.
        <Button variant="primary" onClick={startNewGame}>
          Réessayer
        </Button>
      </div>
    );
  }

  const hasRolled = state.dice.some((v) => v > 0);
  const canRoll = !state.game_over && state.rolls_left > 0 && !isRolling;

  const handleRoll = async () => {
    if (!canRoll) return;
    setIsRolling(true);
    await Promise.all([roll(), new Promise((r) => setTimeout(r, ROLL_ANIMATION_MS))]);
    setIsRolling(false);
  };

  const handleSelect = (figureKey) => {
    if (!hasRolled) return;
    setSelectedFigure((prev) => (prev === figureKey ? null : figureKey));
  };

  const handleConfirm = async () => {
    if (!selectedFigure || isSubmitting) return;
    setIsSubmitting(true);
    await submit(selectedFigure);
    setIsSubmitting(false);
    setSelectedFigure(null);
  };

  const handleNewGame = () => {
    setSelectedFigure(null);
    startNewGame();
  };

  const selectedCategory = CATEGORIES.find((c) => c.key === selectedFigure);

  return (
    <div className="play-page">
      <div className="play-page__table">
        <div className="play-page__table-header">
          <RollsLeftIndicator rollsLeft={state.rolls_left} />
          <span className="play-page__turn">Tour {state.turn + 1} / 13</span>
        </div>

        <DiceBoard
          dice={state.dice}
          kept={state.kept}
          rolling={isRolling}
          onToggleKeep={toggleKeep}
          disabled={!hasRolled || state.rolls_left === 0 || isRolling || state.game_over}
        />

        <Button
          variant="primary"
          onClick={handleRoll}
          disabled={!canRoll}
          className="play-page__roll-btn"
        >
          {hasRolled ? "Relancer" : "Lancer les dés"}
        </Button>
      </div>

      <ScoreSheet
        grid={state.grid}
        validFigures={state.valid_figures}
        potentialScores={state.potential_scores}
        hasRolled={hasRolled}
        selectedFigure={selectedFigure}
        onSelect={handleSelect}
        interactive={!state.game_over}
        upperTotal={state.upper_total}
        upperBonus={state.upper_bonus}
        lowerTotal={state.lower_total}
        totalScore={state.total_score}
      />

      {selectedCategory && (
        <div className="play-page__confirm-bar">
          <span>
            Valider <strong>{selectedCategory.label}</strong> ?
          </span>
          <div className="play-page__confirm-actions">
            <Button variant="secondary" onClick={() => setSelectedFigure(null)}>
              Annuler
            </Button>
            <Button variant="primary" onClick={handleConfirm} disabled={isSubmitting}>
              Valider
            </Button>
          </div>
        </div>
      )}

      {state.game_over && (
        <div className="play-page__game-over">
          <h2>Partie terminée !</h2>
          <p className="play-page__final-score">{state.total_score} points</p>
          <Button variant="primary" onClick={handleNewGame}>
            Nouvelle partie
          </Button>
        </div>
      )}

      <Toast message={error} onDismiss={clearError} />
    </div>
  );
}
