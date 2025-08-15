<script setup>
  import Header from './componenets/Header.vue';
  import CardList from './componenets/CardList.vue';
</script>

<template>
  <div class="bg-white w-4/5 m-auto rouded-xl shadow-xl mt-10">
    <Header />

    <div class="p-10">
      <h2 class="text-3xl font-bold mb-">Все товары</h2>
      <CardList />
    </div>
  </div>
</template>

<style scoped>
</style>
