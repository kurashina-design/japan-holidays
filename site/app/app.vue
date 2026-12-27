<script setup lang="ts">
import type { ContentNavigationItem } from "@nuxt/content";
import { en, ja } from "@nuxt/ui/locale";

const { locale, t } = useI18n();
const localePath = useLocalePath();
const switchLocalePath = useSwitchLocalePath();
const route = useRoute();
const head = useLocaleHead();
const withSlash = <T,>(url: T) => (typeof url === "string" && !url.endsWith("/") ? `${url}/` : url);

const otherLocale = computed(() => (locale.value === "ja" ? "en" : "ja"));
const repository = "https://github.com/kurashina-design/japan-holidays";

useHead(() => ({
  htmlAttrs: { lang: head.value.htmlAttrs?.lang },
  link: head.value.link?.map(l => ({ ...l, href: withSlash(l.href) })),
  meta: head.value.meta?.map(m => (m.property === "og:url" ? { ...m, content: withSlash(m.content) } : m)),
  titleTemplate: (title?: string) => (title && title !== "Japan Holidays" ? `${title} · Japan Holidays` : "Japan Holidays"),
}));

const items = computed(() => [
  { label: t("nav.docs"), to: localePath("/docs/getting-started"), active: route.path.includes("/docs/") },
  { label: t("nav.demo"), to: `${localePath("/")}#demo`, active: false },
]);

const collection = computed(() => (locale.value === "ja" ? "docs_ja" : "docs_en") as "docs_en" | "docs_ja");
const { data: navigation } = await useAsyncData(
  () => `navigation-${locale.value}`,
  () => queryCollectionNavigation(collection.value),
);
// The docs live in one "docs" folder; show its pages without the folder level.
function findDocs(items: ContentNavigationItem[] = []): ContentNavigationItem[] {
  for (const item of items) {
    if (item.path.endsWith("/docs")) return item.children ?? [];
    const found = findDocs(item.children);
    if (found.length) return found;
  }
  return [];
}
const docsNavigation = computed(() => findDocs(navigation.value ?? []));
provide("docsNavigation", docsNavigation);

const searchNavigation = computed(() => [
  { title: t("nav.docs"), path: "/docs", children: docsNavigation.value },
]);
</script>

<template>
  <UApp :locale="locale === 'ja' ? ja : en">
    <UHeader :to="localePath('/')">
      <template #title>
        <span class="flex items-center gap-2">
          <AppLogo class="size-6" />
          <span>Japan Holidays</span>
        </span>
      </template>

      <UNavigationMenu :items="items" />

      <template #right>
        <UContentSearchButton :collapsed="false" class="hidden w-44 lg:flex" />
        <UContentSearchButton class="lg:hidden" />
        <UButton
          :to="switchLocalePath(otherLocale)"
          :locale="false"
          :aria-label="t('nav.languageLabel')"
          :lang="otherLocale"
          icon="i-lucide-languages"
          color="neutral"
          variant="ghost"
        >
          <span class="hidden sm:inline">{{ t("nav.language") }}</span>
        </UButton>
        <UColorModeButton />
        <UButton
          :to="repository"
          target="_blank"
          icon="i-simple-icons-github"
          :aria-label="t('nav.github')"
          color="neutral"
          variant="ghost"
          class="hidden sm:inline-flex"
        />
      </template>

      <template #body>
        <UNavigationMenu :items="items" orientation="vertical" class="-mx-2.5" />
        <USeparator class="my-4" />
        <UContentNavigation :navigation="docsNavigation" highlight />
      </template>
    </UHeader>

    <ClientOnly>
      <SiteSearch :navigation="searchNavigation" />
    </ClientOnly>

    <UMain>
      <NuxtPage />
    </UMain>

    <SiteFooter />
  </UApp>
</template>
