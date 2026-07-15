<script setup>
import { useRoute } from 'vue-router'
import { ref, onMounted, computed } from 'vue'
import { useApplicationStore } from '@/stores/application'
import { useCredentialStore } from '@/stores/auth';

const route = useRoute()
const credential_store = useCredentialStore();
const application_store = useApplicationStore();
const interview_date = ref('')

const application = ref()
const userRole = computed(() => credential_store.getUserRole());



onMounted(async () => {
  application.value = await application_store.getApplicationById(route.params.id)
})

async function updateStatus(statusId) {

  await fetch(`http://127.0.0.1:5000/api/applications/${application.value.id}`, {
    method: 'PUT',
    headers: {
      'Content-Type': 'application/json',
      'Authentication-Token': credential_store.getAuthToken(),
    },
    body: JSON.stringify({
      approval_status_id: statusId,
      interview_date: interview_date.value
    })
  })

  application.value = await application_store.getApplicationById(route.params.id)
}
</script>

<template>

<div class="container mt-4" v-if="application">

<div class="card shadow">

<div class="card-header bg-dark text-white">
<h4>Application Details</h4>
</div>

<div class="card-body">

<h5 class="card-title">Student Information</h5>

<p><strong>Name:</strong> {{ application.student.name }}</p>
<p><strong>CGPA:</strong> {{ application.student.cgpa }}</p>
<p><strong>Skills:</strong> {{ application.student.skills }}</p>

<hr>

<h5 class="card-title">Drive Information</h5>

<p><strong>Job Title:</strong> {{ application.placement_drive.job_title }}</p>
<p><strong>Salary:</strong> {{ application.placement_drive.salary }}</p>
<p><strong>Status:</strong> {{ application.approval_status }}</p>

</div>

<div class="card-footer">

<div v-if="userRole === 'company'" class="mb-3">

<div class="mb-2">
<label>Interview Date</label>
<input type="date" v-model="interview_date" class="form-control">
</div>

<button
class="btn btn-primary btn-sm me-2"
@click="updateStatus(4)"
>
Shortlist
</button>

<button
class="btn btn-danger btn-sm me-2"
@click="updateStatus(3)"
>
Reject
</button>

<button
class="btn btn-success btn-sm"
@click="updateStatus(5)"
>
Select
</button>

</div>

<RouterLink to="/" class="btn btn-secondary btn-sm">
Back to Dashboard
</RouterLink>

</div>

</div>

</div>

</template>