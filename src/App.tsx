import scenesRaw from './data/scenes.yaml?raw';
import flagsRaw from './data/flags.yaml?raw';
import itemsRaw from './data/items.yaml?raw';
import locationsRaw from './data/locations.yaml?raw';
import charactersRaw from './data/characters.yaml?raw';
import commandsRaw from './data/commands.yaml?raw';

import { parseMasterData } from '@novel-engine/core';
import { GameHub, NovelEngineAdapter } from '@novel-engine/hub';
import { MazeRpgEngine } from '@novel-engine/maze-rpg';
import { RunnerActionEngine } from '@novel-engine/runner-action';
import { MemoryGameEngine } from '@novel-engine/memory-game';
import { FlashCalcEngine } from '@novel-engine/flash-calc';
import { SpotDifferenceEngine } from '@novel-engine/spot-difference';
import { TimingGameEngine } from '@novel-engine/timing-game';
import { CodeLabEngine } from '@novel-engine/code-lab';
import '@novel-engine/core/style.css';

const masterData = parseMasterData({
  scenes: scenesRaw,
  flags: flagsRaw,
  items: itemsRaw,
  locations: locationsRaw,
  characters: charactersRaw,
  commands: commandsRaw,
});

export default function App() {
  return (
    <GameHub
      engines={{
        novel: NovelEngineAdapter,
        maze_rpg: MazeRpgEngine,
        runner_action: RunnerActionEngine,
        memory_game: MemoryGameEngine,
        flash_calc: FlashCalcEngine,
        spot_difference: SpotDifferenceEngine,
        timing_game: TimingGameEngine,
        code_lab: CodeLabEngine,
      }}
      initial={{
        engineId: 'novel',
        config: {
          masterData,
          assetsBaseUrl: `${import.meta.env.BASE_URL}assets`,
          initialSceneId: 'scene_opening',
          initialLocationId: 'loc_danchi',
        },
      }}
      initialContext={{ flags: {}, inventory: [], playerStats: {} }}
      defaultTransition="fade"
    />
  );
}
