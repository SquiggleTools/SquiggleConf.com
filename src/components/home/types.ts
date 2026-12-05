import type { ImageMetadata } from "astro";

export type CollageLayout =
	| "avatar-duo"
	| "avatar-pair"
	| "avatar-trio"
	| "duo"
	| "feature-five"
	| "feature-pair"
	| "trio"
	| "trio-compact";

export interface CollagePhoto {
	alt: string;
	objectPosition?: string;
	placeholder?: boolean;
	src: ImageMetadata;
}

export type CollageShape = "avatar" | "photo";

export interface ExploreChoiceData {
	alt: string;
	badgeLabel?: string;
	description: string;
	image: ImageMetadata;
	objectPosition?: string;
	title: string;
}

export interface LunchSpotData {
	alt: string;
	image: ImageMetadata;
	name: string;
	url: string;
}

export interface OverviewDayData {
	date: string;
	day: string;
	events: readonly OverviewEventData[];
}

export interface OverviewEventData {
	alt: string;
	endHour: number;
	entryId: TimelineEntryId;
	image: ImageMetadata;
	location: string;
	name: string;
	startHour: number;
	time: string;
}

export interface PersonCardData {
	image: ImageMetadata;
	name: string;
	placeholder?: boolean;
	qualification: string;
}

export interface PhotoData {
	alt: string;
	image: ImageMetadata;
}

export interface PhotoHighlightData extends PhotoData {
	description: string;
	title: string;
}

export interface TalkCardData extends PersonCardData {
	title: string;
}

export type TimelineEntryId =
	| "after-party"
	| "arrive-urban-wild"
	| "big-rav"
	| "check-in"
	| "cookies-break"
	| "explore-boston"
	| "fireside-chat"
	| "fun-run"
	| "launch-party"
	| "live-podcast-recording"
	| "lunch"
	| "meet-your-mcs"
	| "simons-imax-theater"
	| "talks-afternoon"
	| "talks-late"
	| "talks-morning";

export type TimelineEntryVariant = "break" | "fun-run";

export type TimelineTimeMode = "point" | "range";

export interface VenueData {
	mapUrl: string;
	name: string;
}

export type VenueId = "aquarium" | "nedDevines" | "quincyMarket" | "urbanWild";
