<script setup>
import Cbutton from './components/cbutton.vue';
import {ref} from 'vue'
import Title from "./components/title.vue"
import SearchBar from './components/searchBar.vue';
import result from './components/result.vue'


const searchText = ref('')
const response = ref('')


async function submit() {

  const res = await fetch(`http://127.0.0.1:8000/submit?query=${encodeURIComponent(searchText.value)}`, {
    method:'POST'
  })
  response.value = await res.json()
  

}

</script>

<template>
  <div>
   <Title>
   </Title>

   <SearchBar v-model="searchText">
   </SearchBar>

   <div>
    <br>
   </div>

    <Cbutton @click="submit">
      Submit
    </Cbutton>
   
    <result :model-value="response" />

  </div>

</template>

<style>
#app {
  background-image: linear-gradient(beige,rgb(203, 160, 156),rgb(246, 214, 234));
  
}
</style>


