<script setup>

import {ref} from 'vue'
import {marked} from 'marked'
const search_text = ref('')
const clicked = ref(false)

const result = ref('')

async function submit() {
    clicked.value = true
    if(clicked.value===true && search_text.value.trim()) {
        const ans = await fetch('http://localhost:8000/submit', {
            method: "POST", 
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify({"query": search_text.value})
        })

        const data = await ans.json()
        result.value = data.answer
        clicked.value = false;
        result.value = marked.parse(result.value)

    }

}



</script>


<template>

<div>
    <h1>Species Conservation Research Tool</h1>
</div>

<input v-model="search_text" placeholder="Enter your keywords and questions"/>
<button @click="submit(search_text)">Submit</button>
<div>

</div>

<div class="result" v-html="result"></div>

</template>

<style>

body {
  background: linear-gradient(
    rgb(250,200,300), 
    rgb(41, 182, 65)
  );
}

h1 {
    font-family: 'Poppins';
    font-size: 48px;
    color: rgb(63, 24, 11);
    font-weight: bold;
    text-align: left;
    
}

.result {
     font-family: 'Poppins';
    font-size: 40px;
    color: rgb(63, 24, 11);
    font-weight: bold;
    text-align: left;
}

input {
    padding:10px;
    width:600px;
    height:50px;
    font-size:30px;
    font-family: Georgia;
    border-radius: 3px;
    border-color:cornflowerblue;

}

button {
    background: beige;
    color: brown;
    border:color-mix(in xyz, red 20, brown 80);
    cursor: pointer;
    font-size: 20px;
    font-family:Georgia;
    font-weight: 100;
    border-radius: 15%;
    border-bottom-color: antiquewhite;

}

</style>