import barStools from "~/assets/2027/urban-wild/bar-stools.webp";
import diningStage from "~/assets/2027/urban-wild/dining-stage.webp";
import diningTables from "~/assets/2027/urban-wild/dining-tables.webp";
import loungeBooths from "~/assets/2027/urban-wild/lounge-booths.webp";
import patioNight from "~/assets/2027/urban-wild/patio-night.webp";
import projectedLanes from "~/assets/2027/urban-wild/projected-lanes.webp";
import stage from "~/assets/2027/urban-wild/stage.webp";

import type { PhotoData, PhotoHighlightData } from "./types";

export const urbanWildVenuePhotos: readonly PhotoData[] = [
	{ alt: "Stage and high-top tables under string lights", image: stage },
	{ alt: "Picnic tables in front of a blue-lit stage", image: diningStage },
	{ alt: "Wooden dining tables below hanging ivy", image: diningTables },
	{ alt: "Blue stools overlooking the bar", image: barStools },
];

export const urbanWildAfterPartyHighlights: readonly PhotoHighlightData[] = [
	{
		alt: "Bowling lanes lit by projected games",
		description:
			"Urban Wild has interactive arcade bowling that projects minigames onto the lanes.",
		image: projectedLanes,
		title: "Arcade Bowling",
	},
	{
		alt: "Orange sofas and blue booths in the lounge",
		description:
			"Plenty of places to hang with the other devs you met throughout the day.",
		image: loungeBooths,
		title: "Chillax",
	},
	{
		alt: "Patio with beanbags and glowing cubes",
		description:
			"Step out onto the patio for lawn games and some fresh air under the lights.",
		image: patioNight,
		title: "Patio",
	},
];
