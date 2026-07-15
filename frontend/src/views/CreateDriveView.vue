<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useDriveStore } from '@/stores/drive'
import { useMessageStore } from '@/stores/message'

const router = useRouter()
const drive_store = useDriveStore()
const message_store = useMessageStore()

const job_title = ref('')
const min_cgpa = ref('')
const salary = ref('')
const last_date = ref('')
const remote_work = ref(false)
const description = ref('')

async function createDrive(){

    try {

        await drive_store.createDrive({
            job_title: job_title.value,
            min_cgpa: min_cgpa.value,
            salary: salary.value,
            last_date: last_date.value,
            remote_work: remote_work.value,
            description: description.value
        })

        message_store.updateErrorMessage("Placement drive created successfully")

        router.push('/')

    } catch (err){
        message_store.updateErrorMessage(err.message)
    }
}
</script>

<template>
<div class="container mt-4">

<h2>Create Placement Drive</h2>

<form @submit.prevent="createDrive">

<div class="mb-3">
<label>Job Title</label>
<input class="form-control" v-model="job_title">
</div>

<div class="mb-3">
<label>Minimum CGPA</label>
<input type="number" step="0.1" class="form-control" v-model="min_cgpa">
</div>

<div class="mb-3">
<label>Salary</label>
<input type="number" class="form-control" v-model="salary">
</div>

<div class="mb-3">
<label>Last Date</label>
<input type="date" class="form-control" v-model="last_date">
</div>

<div class="mb-3">
<label>Remote Work</label>
<input type="checkbox" v-model="remote_work">
</div>

<div class="mb-3">
<label>Description (Skills / Experience)</label>
<textarea class="form-control" v-model="description"></textarea>
</div>

<button class="btn btn-primary">Create Drive</button>

</form>

</div>
</template>