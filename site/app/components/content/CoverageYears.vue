<script setup lang="ts">
import metadata from "../../../../data/metadata.json";

// Reads the coverage from data/metadata.json so the docs follow data updates.
const { locale } = useI18n();
</script>

<template>
  <strong>{{ locale === "ja" ? `${metadata.start_year}年～${metadata.end_year}年` : `${metadata.start_year}–${metadata.end_year}` }}</strong>
</template>
