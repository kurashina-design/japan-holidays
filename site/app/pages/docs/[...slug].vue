<script setup lang="ts">
import type { ContentNavigationItem } from "@nuxt/content";

const route = useRoute();
const { locale, t } = useI18n();
const collection = computed(() => (locale.value === "ja" ? "docs_ja" : "docs_en") as "docs_en" | "docs_ja");
const path = computed(() => route.path.replace(/\/$/, ""));

const { data: page } = await useAsyncData(
  () => `page-${path.value}`,
  () => queryCollection(collection.value).path(path.value).first(),
);
if (!page.value) {
  throw createError({ statusCode: 404, statusMessage: t("notFound"), fatal: true });
}

const { data: surround } = await useAsyncData(
  () => `surround-${path.value}`,
  () => queryCollectionItemSurroundings(collection.value, path.value, { fields: ["description"] }),
);

const docsNavigation = inject<Ref<ContentNavigationItem[]>>("docsNavigation", ref([]));

useSeoMeta({
  title: () => page.value?.title,
  description: () => page.value?.description,
  ogTitle: () => page.value?.title,
  ogDescription: () => page.value?.description,
});
</script>

<template>
  <UContainer v-if="page">
    <UPage>
      <template #left>
        <UPageAside>
          <UContentNavigation :navigation="docsNavigation" highlight />
        </UPageAside>
      </template>

      <UPageHeader :title="page.title" :description="page.description" />

      <UPageBody>
        <ContentRenderer :value="page" />
        <USeparator />
        <UContentSurround :surround="surround ?? []" />
      </UPageBody>

      <template v-if="page.body?.toc?.links?.length" #right>
        <UContentToc :title="t('docs.toc')" :links="page.body.toc.links" />
      </template>
    </UPage>
  </UContainer>
</template>
