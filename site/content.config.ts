import { defineCollection, defineContentConfig } from "@nuxt/content";

export default defineContentConfig({
  collections: {
    docs_en: defineCollection({
      type: "page",
      source: { include: "en/**", prefix: "" },
    }),
    docs_ja: defineCollection({
      type: "page",
      source: { include: "ja/**", prefix: "/ja" },
    }),
  },
});
