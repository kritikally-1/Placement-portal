<script setup>
import { useRoute , useRouter} from 'vue-router'
import { ref, onMounted, computed,defineProps } from 'vue'
import { useDriveStore } from '@/stores/drive'
import { useCredentialStore } from '@/stores/auth';
import { useApplicationStore } from '@/stores/application'
import { useMessageStore } from '@/stores/message'

const props = defineProps(['searchQuery'])

const application_store = useApplicationStore()
const message_store = useMessageStore()

const applications = ref([])

const route = useRoute()
const credential_store = useCredentialStore();
const drive_store = useDriveStore();
const router = useRouter()

const drive = ref()
const userRole = computed(() => credential_store.getUserRole());

const alreadyApplied = computed(() =>
  applications.value.some(
    app => app.placement_drive.id === drive.value?.id
  )
)

onMounted(async () => {
  drive.value = await drive_store.getDriveById(route.params.id)

  if (userRole.value === 'student') {
    applications.value = await application_store.getApplications()
  }
})

async function toggleDriveStatus() {

  const newStatus = drive.value.status === "Ongoing"
    ? "Closed"
    : "Ongoing"

  await drive_store.updateDrive(drive.value.id, {
    status: newStatus
  })

  drive.value = await drive_store.getDriveById(route.params.id)
}

async function deleteDrive() {
  await drive_store.deleteDrive(drive.value.id)

  router.push("/")
}

async function applyToDrive() {

  try {

    await fetch('http://127.0.0.1:5000/api/applications', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authentication-Token': credential_store.getAuthToken(),
      },
      body: JSON.stringify({
        placement_drive_id: drive.value.id
      })
    })

    message_store.updateErrorMessage("Application submitted successfully")

    applications.value.push({
      placement_drive: { id: drive.value.id }
    })
  } catch (err) {

    message_store.updateErrorMessage("Failed to apply")

  }
}
</script>

<template>
    <div v-if="drive">
    <h3>Drive Details</h3>

    <p><strong>Job Title:</strong> {{ drive.job_title }}</p>
    <p><strong>Min. CGPA:</strong> {{ drive.min_cgpa }}</p>
    <p><strong>Remote Work:</strong> {{ drive.remote_work }}</p>
    <p><strong>Description:</strong> {{ drive.description }}</p>
    <p><strong>Salary:</strong> {{ drive.salary }}</p>
    <p><strong>Last Date:</strong> {{ drive.last_date }}</p>
    <p><strong>Company:</strong> {{ drive.company_name }}</p>
    <p v-if = "credential_store.getUserRole() === 'admin' || credential_store.getUserRole() === 'company'"><strong>Status:</strong> {{ drive.status }}</p>
    </div>
    <div v-if="(userRole === 'admin' || userRole === 'company')">

      <button
        v-if="drive?.status === 'Ongoing'"
        class="btn btn-warning btn-sm"
        @click="toggleDriveStatus"
      >
        Close Drive
      </button>

      <button
        v-if="drive?.status === 'Closed'"
        class="btn btn-success btn-sm"
        @click="toggleDriveStatus"
      >
        Open Drive
      </button>
      <button
        v-if="userRole === 'admin' || userRole === 'company'"
        class="btn btn-danger btn-sm ms-2"
        @click="deleteDrive"
      >
        Delete Drive
      </button>

    </div>
    <div v-if="userRole === 'student'">

      <button
        v-if="!alreadyApplied"
        class="btn btn-success"
        @click="applyToDrive"
      >
      Apply for this Drive
      </button>

      <button
        v-else
        class="btn btn-secondary"
        disabled
      >
      Already Applied
      </button>

    </div>
    <RouterLink :to="`/`" class="btn btn-primary btn-sm">Dashboard</RouterLink>
</template>