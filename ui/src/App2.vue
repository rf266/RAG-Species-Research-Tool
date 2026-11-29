<script setup>

import {ref} from 'vue'

const search_text = ref('')
const clicked = ref(false)

const result = ref('')

async function submit() {
    if(clicked.value===true && search_text.value.trim()) {
        const ans = await fetch('http://localhost:8000/submit', {
            method: "POST", 
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify({"query": search_text.value})
        })

        result.value = await ans.json()
        result.value = result.answer
        clicked.value = false;

    }

}

</script>


<template>
<input v-model="search_text" placeholder="Enter your keywords and questions"/>
<button @click="submit(search_text)">Submit</button>
<div>

</div>

<p> {{ result }} </p>

</template>

<style scoped>



</style>