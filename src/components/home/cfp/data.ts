import dillonMulroy from "~/assets/avatars/dillon-mulroy.webp";
import fredKSchott from "~/assets/avatars/fred-k-schott.webp";
import kadiKraman from "~/assets/avatars/kadi-kraman.webp";
import maddyMontaquila from "~/assets/avatars/maddy-montaquila.webp";
import nickNisi from "~/assets/avatars/nick-nisi.webp";
import ryanDahl from "~/assets/avatars/ryan-dahl.webp";
import scottTolinski from "~/assets/avatars/scott-tolinski.webp";
import thePrimeagen from "~/assets/avatars/theprimeagen.webp";
import tjDevries from "~/assets/avatars/tj-devries.webp";
import wesBos from "~/assets/avatars/wes-bos.webp";

import type { PersonCardData } from "../types";

export interface CfpPersonData extends PersonCardData {
	detail?: string;
}

export const cfpLineup = [
	{
		image: fredKSchott,
		name: "Fred K. Schott",
		qualification: "co-creator of Astro",
	},
	{
		image: kadiKraman,
		name: "Kadi Kraman",
		qualification: "engineer @ Expo",
	},
	{
		image: thePrimeagen,
		name: "ThePrimeagen",
		qualification: "video game dev",
	},
	{
		image: wesBos,
		name: "Wes Bos",
		qualification: "Syntax.fm host",
	},
	{
		image: scottTolinski,
		name: "Scott Tolinski",
		qualification: "Syntax.fm host",
	},
	{
		image: maddyMontaquila,
		name: "Maddy Montaquila",
		qualification: "Aspire product lead",
	},
	{
		image: tjDevries,
		name: "TJ DeVries",
		qualification: "Neovim core team",
	},
	{
		image: ryanDahl,
		name: "Ryan Dahl",
		qualification: "creator of Node.js and Deno",
	},
	{
		image: dillonMulroy,
		name: "Dillon Mulroy",
		qualification: "engineer @ Anthropic",
	},
	{
		image: nickNisi,
		name: "Nick Nisi",
		qualification: "AI DX @ WorkOS",
	},
] satisfies readonly CfpPersonData[];
