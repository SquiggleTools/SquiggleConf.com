import { eventDate, eventDateEve } from "~/data/event";

import type { OverviewDayData } from "./types";

import { venues } from "./data";

export const overviewDays = [
	{
		date: eventDateEve,
		day: "Thursday",
		events: [
			{
				entryId: "launch-party",
				location: venues.nedDevines.name,
				name: "Launch Party",
				startHour: 18,
			},
		],
	},
	{
		date: eventDate,
		day: "Friday",
		events: [
			{
				entryId: "fun-run",
				location: venues.aquarium.name,
				name: "Fun Run",
				startHour: 7,
			},
			{
				entryId: "simons-imax-theater",
				location: venues.aquarium.name,
				name: "Talks in an IMAX Theater",
				startHour: 9,
			},
			{
				entryId: "lunch",
				location: venues.quincyMarket.name,
				name: "Lunch",
				startHour: 12,
			},
			{
				entryId: "explore-boston",
				location: "Boston",
				name: "Explore Boston",
				startHour: 15.5,
			},
			{
				entryId: "live-podcast-recording",
				location: venues.urbanWild.name,
				name: "Technical Conversations",
				startHour: 18,
			},
			{
				entryId: "after-party",
				location: venues.urbanWild.name,
				name: "After Party",
				startHour: 19.5,
			},
		],
	},
] satisfies readonly OverviewDayData[];
