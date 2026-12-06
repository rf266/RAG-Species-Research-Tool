<script setup>

import {ref} from 'vue'
import {marked} from 'marked'
const search_text = ref('')
const clicked = ref(false)
const unparsed = ref('')
const result = ref('')

async function submit() {
    clicked.value = true
    result.value = "Result loading..."
    if(clicked.value===true && search_text.value.trim()) {
        const ans = await fetch('http://localhost:8000/submit', {
            method: "POST", 
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify({"query": search_text.value})
        })

        const data = await ans.json()
        unparsed.value = data.answer
        clicked.value = false;
        search_text.value="Enter keywords and query"
        result.value = marked.parse(unparsed.value)
        console.log(result.value)
    }
    
}



</script>


<template>
    <main class="app">

<div>
    <h1>Species Conservation Research Tool</h1>
</div>

<div>
<input v-model="search_text" placeholder="Enter your keywords and questions"/>
 <button @click="submit(search_text)">Submit</button>
</div>
<div>
   

</div>


<div class="result" v-html="result"></div>
 </main>

</template>

<style>

* {
  box-sizing: border-box;
}


body {
  background: linear-gradient(
    rgb(175, 214, 208), 
    #ffffff
  );

  min-width: 0;
  min-height: 0;

}

h1 {
    font-family: Calibri, 'Trebuchet MS', sans-serif;
    font-size: 48px;
    color: rgb(11, 32, 63);
    text-align: left;

    
}

.result {
    font-family: Calibri, 'Trebuchet MS', sans-serif;
    color: rgb(11, 32, 63);
    font-size: medium;
    border: 10px;
    margin: 10px 0 10px;    
    width:100%;
    max-width:none;
}

.result p {
    font-family: Calibri, 'Trebuchet MS', sans-serif;
    color: rgb(11, 32, 63);
   
    font-style: italic;
    
}

.result thead {
    font-family: Calibri, 'Trebuchet MS', sans-serif;
    color: rgb(11, 32, 63);
    background-color: rgb(157, 228, 204);
}

.result th {
    font-family: Calibri, 'Trebuchet MS', sans-serif;
    color: rgb(11, 32, 63);
    font-weight:bold;
    text-align:left;
    border: 2px solid;
    border-radius: 5px;
    border-color:rgb(62, 81, 93);
    overflow-wrap:anywhere;
}

.result table {
    width:100%;
    table-layout: fixed;
    border-collapse: collapse;
}

.result td {
    border: 2px solid;
    border-radius: 3px;
    border-color:rgb(62, 81, 93);
    overflow-wrap:anywhere;
}

.result ol,
.result ul {
    font-family: Calibri, 'Trebuchet MS', sans-serif;
    color: rgb(11, 32, 63);
    font-weight:bold;

}


input {
    padding:10px;
    width:400px;
    height:30px;
    font-size:20px;
    font-family: Calibri, 'Trebuchet MS', sans-serif;
    border-radius: 20px;
    border-color:rgb(1, 62, 53);
    flex:auto;
    margin: 10px 0 10px;

}

button {
    background: rgb(188, 211, 211);
    color: rgb(3, 3, 5);
    cursor: pointer;
    font-weight: bold;
    font-size: 20px;
    font-family: Calibri, 'Trebuchet MS', sans-serif;
    font-weight: 100;
    border-radius: 5%;
    border-bottom-color: antiquewhite;
    margin: 20px 10 10px;
    gap:10px;
    
    
}

.app {
    padding: 40px;
    width:100%;
    max-width: none;
}

</style>