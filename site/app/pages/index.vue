<script setup lang="ts">
import metadata from "../../../data/metadata.json";

const { t } = useI18n();
const coverage = { start: metadata.start_year, end: metadata.end_year };
const localePath = useLocalePath();

useSeoMeta({
  title: "Japan Holidays",
  description: () => t("hero.description"),
  ogTitle: "Japan Holidays",
  ogDescription: () => t("hero.description"),
});

const features = computed(() =>
  [
    ["official", "i-lucide-landmark"],
    ["offline", "i-lucide-wifi-off"],
    ["languages", "i-lucide-code"],
    ["era", "i-lucide-calendar-days"],
  ].map(([key, icon]) => ({
    title: t(`features.${key}.title`),
    description: t(`features.${key}.description`),
    icon,
  })),
);

const installs = [
  { label: "Java", slot: "java", code: "<dependency>\n  <groupId>jp.kurashina</groupId>\n  <artifactId>japan-holidays</artifactId>\n  <version>1.0.0</version>\n</dependency>" },
  { label: "Node.js", slot: "node", code: "npm install @kurashina-design/japan-holidays" },
  { label: "Python", slot: "python", code: "pip install japan-holidays" },
];
</script>

<template>
  <div>
    <div class="relative overflow-hidden">
      <div class="hero-tatewaku pointer-events-none absolute inset-0 -z-10" aria-hidden="true" />
      <UPageHero
        :title="t('hero.title')"
        :description="t('hero.description')"
        :links="[
          { label: t('hero.start'), to: localePath('/docs/getting-started'), trailingIcon: 'i-lucide-arrow-right', size: 'xl' },
          { label: t('hero.demo'), to: '#demo', color: 'neutral', variant: 'subtle', size: 'xl' },
        ]"
      >
        <template #headline>
          <UBadge :label="t('hero.badge')" variant="subtle" />
        </template>
      </UPageHero>
    </div>

    <UPageSection :title="t('features.title')" :features="features" />

    <UPageSection id="demo" :title="t('demo.title')" :description="t('demo.description')">
      <HolidayExplorer />
    </UPageSection>

    <UPageSection :title="t('install.title')">
      <UTabs :items="installs" class="max-w-2xl mx-auto w-full">
        <template v-for="item in installs" :key="item.slot" #[item.slot]>
          <pre class="text-sm bg-elevated rounded-md p-4 overflow-x-auto"><code>{{ item.code }}</code></pre>
        </template>
      </UTabs>
    </UPageSection>

    <UPageSection :title="t('brand.title')" :description="t('brand.description')">
      <template #headline>
        <div class="flex justify-center mb-2">
          <BrandLogo class="h-8 sm:h-10" />
        </div>
      </template>
      <template #links>
        <UButton :label="t('brand.link')" to="https://github.com/kurashina-design" target="_blank" icon="i-simple-icons-github" color="neutral" variant="outline" />
      </template>
    </UPageSection>

    <UPageSection
      :title="t('source.title')"
      :description="t('source.description', coverage)"
      :links="[{ label: t('source.link'), to: localePath('/docs/data-and-license'), color: 'neutral', variant: 'outline', trailingIcon: 'i-lucide-arrow-right' }]"
    />
  </div>
</template>
