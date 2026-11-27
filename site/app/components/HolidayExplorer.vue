<script setup lang="ts">
import type { TableColumn } from "@nuxt/ui";
import { getHoliday, getHolidays, type Holiday } from "@kurashina-design/japan-holidays";
import metadata from "../../../data/metadata.json";

const { t, locale } = useI18n();
const startYear = metadata.start_year;
const endYear = metadata.end_year;

// useState keeps the prerendered year and the hydrated year the same.
const year = useState("explorer-year", () =>
  Math.min(Math.max(new Date().getFullYear(), startYear), endYear),
);
const years = Array.from({ length: endYear - startYear + 1 }, (_, i) => endYear - i);
const holidays = computed(() => getHolidays(year.value));

const weekday = (date: string) =>
  new Intl.DateTimeFormat(locale.value, { weekday: "short", timeZone: "UTC" }).format(
    new Date(`${date}T00:00:00Z`),
  );

const columns = computed<TableColumn<Holiday>[]>(() => [
  { accessorKey: "date", header: t("demo.date") },
  { id: "weekday", header: t("demo.weekday"), cell: ({ row }) => weekday(row.original.date) },
  { accessorKey: "name", header: t("demo.name") },
  { accessorKey: "japaneseEraDate", header: t("demo.era") },
]);

const date = ref(`${year.value}-11-23`);
const result = computed(() => {
  const value = date.value;
  if (!/^\d{4}-\d{2}-\d{2}$/.test(value)) return null;
  const y = Number(value.slice(0, 4));
  if (y < startYear || y > endYear) {
    return { color: "warning" as const, text: t("demo.outOfRange", { start: `${startYear}-01-01`, end: `${endYear}-12-31` }) };
  }
  try {
    const holiday = getHoliday(value);
    return holiday
      ? { color: "success" as const, text: t("demo.isHoliday", { date: value, name: holiday.name }) }
      : { color: "neutral" as const, text: t("demo.notHoliday", { date: value }) };
  } catch {
    return null;
  }
});
</script>

<template>
  <div class="grid gap-8 lg:grid-cols-3">
    <UCard class="lg:col-span-2">
      <template #header>
        <div class="flex flex-wrap items-center justify-between gap-3">
          <p class="font-semibold text-highlighted">
            {{ t("demo.count", { count: holidays.length, year }) }}
          </p>
          <UFormField :label="t('demo.year')" orientation="horizontal">
            <USelect v-model="year" :items="years" class="w-28" />
          </UFormField>
        </div>
      </template>
      <UTable :data="[...holidays]" :columns="columns" class="-m-4 sm:-m-6" />
    </UCard>

    <UCard>
      <template #header>
        <p class="font-semibold text-highlighted">{{ t("demo.check") }}</p>
      </template>
      <div class="space-y-4">
        <UFormField :label="t('demo.date')">
          <UInput v-model="date" type="date" :min="`${startYear}-01-01`" :max="`${endYear}-12-31`" class="w-full" />
        </UFormField>
        <UAlert v-if="result" :color="result.color" variant="subtle" :title="result.text" aria-live="polite" />
        <pre class="text-xs bg-elevated rounded-md p-3 overflow-x-auto"><code>getHoliday("{{ date }}")</code></pre>
      </div>
    </UCard>
  </div>
</template>
