import barStools from "~/assets/2027/urban-wild/bar-stools.webp";
import bowlingBalls from "~/assets/2027/urban-wild/bowling-balls.webp";
import bowlingLounge from "~/assets/2027/urban-wild/bowling-lounge.webp";
import diningStage from "~/assets/2027/urban-wild/dining-stage.webp";
import diningTables from "~/assets/2027/urban-wild/dining-tables.webp";
import lanes from "~/assets/2027/urban-wild/lanes.webp";
import loungeBooths from "~/assets/2027/urban-wild/lounge-booths.webp";
import loungeSculpture from "~/assets/2027/urban-wild/lounge-sculpture.webp";
import mezzanine from "~/assets/2027/urban-wild/mezzanine.webp";
import patioDay from "~/assets/2027/urban-wild/patio-day.webp";
import patioNight from "~/assets/2027/urban-wild/patio-night.webp";
import pingPong from "~/assets/2027/urban-wild/ping-pong.webp";
import projectedLanes from "~/assets/2027/urban-wild/projected-lanes.webp";
import purpleLounge from "~/assets/2027/urban-wild/purple-lounge.webp";
import stage from "~/assets/2027/urban-wild/stage.webp";

import type { PhotoData } from "./types";

export const urbanWildVenuePhotos: readonly PhotoData[] = [
	{ alt: "Stage and high-top tables under string lights", image: stage },
	{ alt: "Picnic tables in front of a blue-lit stage", image: diningStage },
	{ alt: "Wooden dining tables below hanging ivy", image: diningTables },
	{ alt: "Blue stools overlooking the bar", image: barStools },
];

export const urbanWildBowlingPhotos: readonly PhotoData[] = [
	{ alt: "Bowling lanes lit by projected games", image: projectedLanes },
	{ alt: "Lounge seating facing the bowling lanes", image: bowlingLounge },
	{ alt: "Bowling lanes below glowing red screens", image: lanes },
	{ alt: "Bowling balls racked beside the lanes", image: bowlingBalls },
];

export const urbanWildLoungePhotos: readonly PhotoData[] = [
	{ alt: "Round tables on the upper level", image: mezzanine },
	{ alt: "Lounge sofas and a red sculpture", image: loungeSculpture },
	{ alt: "Open-air patio with games and tables", image: patioDay },
	{ alt: "Patio with beanbags and glowing cubes", image: patioNight },
	{ alt: "Ping pong table across from the bar", image: pingPong },
	{ alt: "Orange sofas and blue booths in the lounge", image: loungeBooths },
	{ alt: "Orange and blue lounge by a purple bar", image: purpleLounge },
];
