<script setup>
const props = defineProps(['modelValue'])
const emit = defineEmits(['update:modelValue'])

</script>


<template>
    <div>
        <input :value="props.modelValue"
        @input="emit('update:modelValue', $event.target.value)" type="text" placeholder="enter kws"/>
        <br>
    </div>
</template>

<style scoped>
input {
    padding:10px;
    width:600px;
    height:50px;
    font-size:30px;
    font-family: Georgia;
    border-radius: 3px;
    border-color:cornflowerblue;

}
</style>