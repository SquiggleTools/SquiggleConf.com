import duck2 from "~/assets/2027/duck-2.webp";
import funrun1 from "~/assets/2027/fun-run-1.webp";
import lunchWickedLobsta from "~/assets/2027/lunch-wicked-lobsta.webp";
import simonsTheater from "~/assets/2027/simons-theater.webp";
import projectedLanes from "~/assets/2027/urban-wild/projected-lanes.webp";
import stage from "~/assets/2027/urban-wild/stage.webp";
import networking from "~/assets/stills/attendees-networking.webp";
import { eventDate, eventDateEve } from "~/data/event";

import type { OverviewDayData } from "../types";

import { venues } from "../data";

export const overviewDays = [
	{
		date: eventDateEve,
		day: "Thursday",
		events: [
			{
				alt: "People networking at SquiggleConf",
				endHour: 21,
				entryId: "launch-party",
				image: networking,
				location: venues.nedDevines.name,
				name: "Launch Party",
				startHour: 18,
				time: "6-9pm",
			},
		],
	},
	{
		date: eventDate,
		day: "Friday",
		events: [
			{
				alt: "Fun Run route by the waterfront",
				endHour: 7.5,
				entryId: "fun-run",
				image: funrun1,
				location: venues.aquarium.name,
				name: "Fun Run",
				startHour: 7,
				time: "7am",
			},
			{
				alt: "Presenter on stage inside the Simons IMAX Theater",
				endHour: 15.5,
				entryId: "simons-imax-theater",
				image: simonsTheater,
				location: venues.aquarium.name,
				name: "Talks in an IMAX Theater",
				startHour: 9,
				time: "9am-3:30pm",
			},
			{
				alt: "Wicked Lobsta lobster roll",
				endHour: 14,
				entryId: "lunch",
				image: lunchWickedLobsta,
				location: venues.quincyMarket.name,
				name: "Lunch",
				startHour: 12,
				time: "12pm",
			},
			{
				alt: "Duck boat on the water",
				endHour: 18,
				entryId: "explore-boston",
				image: duck2,
				location: "Boston",
				name: "Explore Boston",
				startHour: 15.5,
				time: "3:30pm",
			},
			{
				alt: "Stage and high-top tables under string lights",
				endHour: 19.5,
				entryId: "live-podcast-recording",
				image: stage,
				location: venues.urbanWild.name,
				name: "Technical Conversations",
				startHour: 18,
				time: "6-7:30pm",
			},
			{
				alt: "Bowling lanes lit by projected games",
				endHour: 21,
				entryId: "after-party",
				image: projectedLanes,
				location: venues.urbanWild.name,
				name: "After Party",
				startHour: 19.5,
				time: "7:30pm",
			},
		],
	},
] satisfies readonly OverviewDayData[];
