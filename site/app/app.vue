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
        />
      </template>

      <template #body>
        <UNavigationMenu :items="items" orientation="vertical" class="-mx-2.5" />
        <USeparator class="my-4" />
        <UContentNavigation :navigation="docsNavigation" highlight />
      </template>
    </UHeader>

    <UMain>
      <NuxtPage />
    </UMain>

    <USeparator />

    <UFooter>
      <template #left>
        <div class="text-sm text-muted space-y-1">
          <ULink to="https://github.com/kurashina-design" target="_blank" class="mb-3 flex items-center gap-2">
            <span>{{ t("footer.by") }}</span>
            <BrandLogo class="h-4" />
          </ULink>
          <p>{{ t("footer.copyright") }}</p>
          <p>{{ t("footer.data") }}</p>
        </div>
      </template>
      <template #right>
        <i18n-t keypath="footer.builtWith" tag="p" class="text-sm text-muted">
          <template #nuxt><ULink to="https://nuxt.com" target="_blank" class="text-highlighted">Nuxt</ULink></template>
          <template #ui><ULink to="https://ui.nuxt.com" target="_blank" class="text-highlighted">Nuxt UI</ULink></template>
          <template #content><ULink to="https://content.nuxt.com" target="_blank" class="text-highlighted">Nuxt Content</ULink></template>
        </i18n-t>
      </template>
    </UFooter>
  </UApp>
</template>
