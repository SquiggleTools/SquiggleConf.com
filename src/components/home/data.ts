import duck1 from "~/assets/2027/duck-1.webp";
import duck2 from "~/assets/2027/duck-2.webp";
import lunchBerryTwist from "~/assets/2027/lunch-berry-twist.webp";
import lunchBostonChowda from "~/assets/2027/lunch-boston-chowda.webp";
import lunchRegina from "~/assets/2027/lunch-regina.webp";
import lunchSalad from "~/assets/2027/lunch-salad.webp";
import lunchWickedLobsta from "~/assets/2027/lunch-wicked-lobsta.webp";
import maddyMontaquila from "~/assets/2027/maddy.webp";
import placeholder1 from "~/assets/2027/placeholder-1.webp";
import placeholder2 from "~/assets/2027/placeholder-2.webp";
import placeholder3 from "~/assets/2027/placeholder-3.webp";
import placeholder4 from "~/assets/2027/placeholder-4.webp";
import placeholder5 from "~/assets/2027/placeholder-5.webp";
import placeholder6 from "~/assets/2027/placeholder-6.webp";
import placeholder7 from "~/assets/2027/placeholder-7.webp";
import rest1 from "~/assets/2027/rest-1.webp";
import tjDevries from "~/assets/avatars/tj-devries.webp";
import timelineFish1 from "~/assets/design/timeline-fish-1.svg?raw";
import timelineFish2 from "~/assets/design/timeline-fish-2.svg?raw";
import timelineFish3 from "~/assets/design/timeline-fish-3.svg?raw";
import timelineFish4 from "~/assets/design/timeline-fish-4.svg?raw";
import timelineFish5 from "~/assets/design/timeline-fish-5.svg?raw";
import { eventDate, eventDateEve } from "~/data/event";

import type {
	ExploreChoiceData,
	LunchSpotData,
	OverviewDayData,
	TalkCardData,
	VenueData,
	VenueId,
} from "./types";

const talksSessions = [
	{
		image: placeholder1,
		name: "To Be Announced",
		placeholder: true,
		qualification: "slipped and fell into developer tooling",
		title: "Bugs Hate This: One Simple Trick to make AI Less Sloppy",
	},
	{
		image: placeholder2,
		name: "Your Name Here",
		placeholder: true,
		qualification: "maintainer of a package in your lockfile",
		title: "The Package You've Never Heard Of That Runs Half the Internet",
	},
	{
		image: placeholder3,
		name: "Speaker Loading...",
		placeholder: true,
		qualification: "accidentally became a language designer",
		title: "One Small Syntax Change, One Giant Migration Guide",
	},
];

const lateTalksSessions = [
	{
		image: placeholder3,
		name: "Placeholder McPlaceholderface",
		placeholder: true,
		qualification: "TypeScript whisperer",
		title: "Why Is This Type Slow?",
	},
	{
		image: placeholder7,
		name: "Your Favorite Developer",
		placeholder: true,
		qualification: "local development maximalist",
		title: "The 42-Second Dev Loop",
	},
];

const afternoonTalksSessions = [
	{
		image: placeholder5,
		name: "Mysterious Industry Person",
		placeholder: true,
		qualification: "compiler engineer and standards enjoyer",
		title: "The Runtime Is Lying To You",
	},
	{
		image: placeholder6,
		name: "Anonymous Core Team Member",
		placeholder: true,
		qualification: "spends their days reading specification prose",
		title: "The Feature Everyone Uses Incorrectly",
	},
	{
		image: placeholder4,
		name: "Future Squiggle Speaker",
		placeholder: true,
		qualification: "creator of an unreasonable amount of tooling",
		title: "Making Developers 3% Faster at Enormous Personal Cost",
	},
];

const lunchSpotOptions = [
	{
		alt: "Boston & Maine Fish Company seafood plate",
		image: lunchBostonChowda,
		name: "Boston & Maine Fish Company",
		url: "https://faneuilhallmarketplace.com/go/boston-and-maine-fish-company",
	},
	{
		alt: "Regina Pizzeria pizza slices",
		image: lunchRegina,
		name: "Regina Pizzeria",
		url: "https://faneuilhallmarketplace.com/go/regina-pizzeria",
	},
	{
		alt: "Wicked Lobsta lobster roll",
		image: lunchWickedLobsta,
		name: "Wicked Lobsta",
		url: "https://faneuilhallmarketplace.com/go/wicked-lobsta",
	},
	{
		alt: "The Berry Twist dessert cup",
		image: lunchBerryTwist,
		name: "The Berry Twist",
		url: "https://faneuilhallmarketplace.com/go/the-berry-twist",
	},
	{
		alt: "Green Organic Bowl salad",
		image: lunchSalad,
		name: "Green Organic Bowl",
		url: "https://faneuilhallmarketplace.com/go/green-organic-bowl",
	},
];

export const exploreChoices = [
	{
		alt: "Duck boat on the water",
		badgeLabel: "19 spots left",
		description:
			"A SquiggleConf tradition: an amphibious boat. See more of the city in one shot with a classic Boston ride.",
		image: duck2,
		title: "Duck Boat Tour",
	},
	{
		alt: "Scavenger hunt clue card",
		description:
			"A loose city walk with clues, checkpoints, and small teams racing to win a big prize.",
		image: duck1,
		title: "Scavenger Hunt",
	},
	{
		alt: "Quiet place to rest up",
		description:
			"Take a quiet block to recharge, reset, and come back ready for the evening without over-scheduling the day.",
		image: rest1,
		objectPosition: "10% center",
		title: "Rest Up",
	},
] satisfies readonly ExploreChoiceData[];

export const overviewDays = [
	{
		date: eventDateEve,
		day: "Thursday",
		events: [{ entryId: "launch-party", name: "Launch Party", time: "6-9pm" }],
	},
	{
		date: eventDate,
		day: "Friday",
		events: [
			{ entryId: "fun-run", name: "Fun Run", time: "7am" },
			{
				entryId: "simons-imax-theater",
				name: "Talks in an IMAX Theater",
				time: "9am-3:30pm",
			},
			{ entryId: "lunch", name: "Lunch", time: "12pm" },
			{ entryId: "explore-boston", name: "Explore Boston", time: "3:30pm" },
			{
				entryId: "live-podcast-recording",
				name: "Technical Conversations",
				time: "6-7:30pm",
			},
			{ entryId: "after-party", name: "After Party", time: "7:30pm" },
		],
	},
] satisfies readonly OverviewDayData[];

export const venues = {
	aquarium: {
		mapUrl: "https://maps.app.goo.gl/FodmfsLGZYALV1Hh9",
		name: "New England Aquarium",
	},
	nedDevines: {
		mapUrl: "https://maps.app.goo.gl/rD3zWzuJ1U9VuSdN9",
		name: "Ned Devine's",
	},
	quincyMarket: {
		mapUrl: "https://maps.app.goo.gl/mQyHoaGZgip8pfux5",
		name: "Quincy Market",
	},
	urbanWild: {
		mapUrl: "https://maps.app.goo.gl/ADbjjYdyB3AVstH67",
		name: "Urban Wild Boston",
	},
} satisfies Record<VenueId, VenueData>;

export const talkBlocks = {
	afternoon: afternoonTalksSessions,
	lateMorning: lateTalksSessions,
	morning: talksSessions,
} satisfies Record<
	"afternoon" | "lateMorning" | "morning",
	readonly TalkCardData[]
>;

export const timelineMCs = [
	{
		image: maddyMontaquila,
		name: "Maddy Montaquila",
		qualification: "Aspire product lead at Microsoft",
	},
	{
		image: tjDevries,
		name: "TJ DeVries",
		qualification: "neovim core team",
	},
];

export const lunchSpots = lunchSpotOptions satisfies readonly LunchSpotData[];
export const timelineFish = [
	timelineFish1,
	timelineFish2,
	timelineFish3,
	timelineFish4,
	timelineFish5,
] as const;
