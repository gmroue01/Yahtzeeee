import { useTrainingSocket } from "../hooks/useTrainingSocket";
import DiceBoard from "../components/dice/DiceBoard";
import ScoreSheet from "../components/scoresheet/ScoreSheet";
import LiveGameFeed from "../components/training/LiveGameFeed";
import RewardChart from "../components/charts/RewardChart";
import WinrateChart from "../components/charts/WinrateChart";
import AvgScoreChart from "../components/charts/AvgScoreChart";
import { computeSectionTotals } from "../utils/scoreTotals";
import "./ModelWatchPage.css";

export default function ModelWatchPage() {
  const { connected, liveGame, metricsHistory, log } = useTrainingSocket();
  const hasRolled = liveGame.dice.some((v) => v > 0);
  const { upperTotal, upperBonus, lowerTotal } = computeSectionTotals(liveGame.grid);

  return (
    <div className="model-watch">
      <div className="model-watch__status">
        <span className={`model-watch__dot ${connected ? "is-connected" : ""}`} />
        {connected ? "Connecté au flux d'entraînement" : "En attente de connexion…"}
        {liveGame.episode != null && <span className="model-watch__episode">Épisode {liveGame.episode}</span>}
      </div>

      <div className="model-watch__row">
        <div className="model-watch__game">
          <DiceBoard
            dice={liveGame.dice}
            kept={liveGame.kept}
            rolling={false}
            onToggleKeep={() => {}}
            disabled
          />
          <ScoreSheet
            grid={liveGame.grid}
            hasRolled={hasRolled}
            interactive={false}
            upperTotal={upperTotal}
            upperBonus={upperBonus}
            lowerTotal={lowerTotal}
            totalScore={liveGame.totalScore}
          />
        </div>

        <div className="model-watch__side">
          <LiveGameFeed entries={log} />
        </div>
      </div>

      <div className="model-watch__charts">
        <RewardChart data={metricsHistory} />
        <WinrateChart data={metricsHistory} />
        <AvgScoreChart data={metricsHistory} />
      </div>
    </div>
  );
}
