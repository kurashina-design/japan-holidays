import { fileURLToPath } from "node:url";

const baseURL = process.env.NUXT_APP_BASE_URL || "/";
const siteOrigin = process.env.SITE_ORIGIN || "https://japan-holidays.kurashina.jp";

export default defineNuxtConfig({
  compatibilityDate: "2026-11-01",
  modules: ["@nuxt/ui", "@nuxt/content", "@nuxtjs/i18n"],
  seoFiles: { origin: siteOrigin, exclude: [] },
  css: ["~/assets/css/main.css"],
  devtools: { enabled: false },

  // A fixed, uncommon port avoids clashes with other local projects.
  devServer: { port: 4300 },

  // The site imports the library source so the demo always uses the
  // bundled data in this repository.
  alias: {
    "@kurashina-design/japan-holidays": fileURLToPath(
      new URL("../packages/node/src/index.ts", import.meta.url),
    ),
  },

  typescript: {
    // The demo type-checks the library source through the alias above.
    // The library has its own stricter check, so keep Nuxt's extra index
    // check from reporting it twice.
    tsConfig: { compilerOptions: { noUncheckedIndexedAccess: false } },
    nodeTsConfig: { compilerOptions: { types: ["node"] } },
  },

  app: {
    head: {
      link: [{ rel: "icon", type: "image/svg+xml", href: `${baseURL}favicon.svg` }],
    },
  },

  ui: {
    fonts: false,
  },

  icon: {
    serverBundle: { collections: ["lucide", "simple-icons"] },
    clientBundle: { scan: true },
  },

  content: {
    experimental: { sqliteConnector: "native" },
    build: {
      markdown: {
        highlight: {
          theme: { default: "github-light", dark: "github-dark" },
          langs: ["java", "kotlin", "ts", "js", "python", "xml", "json", "bash"],
        },
      },
    },
  },

  i18n: {
    baseUrl: siteOrigin,
    defaultLocale: "en",
    strategy: "prefix_except_default",
    detectBrowserLanguage: false,
    locales: [
      { code: "en", language: "en", name: "English", file: "en.json" },
      { code: "ja", language: "ja", name: "日本語", file: "ja.json" },
    ],
  },

  nitro: {
    prerender: {
      crawlLinks: true,
      routes: ["/", "/ja", "/search/en.json", "/search/ja.json"],
      failOnError: true,
    },
  },
});
