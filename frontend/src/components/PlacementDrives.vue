<script setup>
import { RouterLink} from 'vue-router'
import { useCredentialStore } from '@/stores/auth';
import { useDriveStore } from '@/stores/drive';
import { onMounted, ref, computed, defineProps } from 'vue';
import { useApplicationStore } from '@/stores/application'

const credential_store = useCredentialStore();
const application_store = useApplicationStore()
const drive_store = useDriveStore();
const drives = ref([]);
const applications = ref([])
const props = defineProps(['searchQuery'])

onMounted(async () => {
    if (credential_store.getUserRole() === 'admin' || credential_store.getUserRole() === 'student') {
        try {
            drives.value = await drive_store.getDrives();
        } catch (errorMessage) {
            console.error(errorMessage);            
        }
    }
    if (credential_store.getUserRole() === 'company') {
        try {
            drives.value = await drive_store.getDriveByCompany();
        } catch (errorMessage) {
            console.error(errorMessage);            
        }
    }
    applications.value = await application_store.getApplications()
     
});
function getDriveApplications(driveId) {
  return applications.value.filter(
    app => app.placement_drive.id === driveId
  )
}

const appliedDrives = computed(() =>
  drives.value.filter(d =>
    applications.value.some(app => app.placement_drive.id === d.id)
  )
)

const availableDrives = computed(() =>
  filteredDrives.value.filter(d =>
    !applications.value.some(app => app.placement_drive.id === d.id)
  )
)
function getApplicationsByStatus(driveId, status) {
  return applications.value.filter(
    app => app.placement_drive.id === driveId && app.approval_status === status
  )
}
function getStatusClass(status) {
  return {
    'table-warning': status === 'Pending',
    'table-primary': status === 'Shortlisted',
    'table-danger': status === 'Rejected',
    'table-success': status === 'Selected'
  }
}
const filteredDrives = computed(() => {
  const query = (props.searchQuery || '').toLowerCase()

  return drives.value.filter(d =>
    (d.job_title || '').toLowerCase().includes(query) ||
    (d.company_name || '').toLowerCase().includes(query) ||
    (d.description || '').toLowerCase().includes(query)
  )
})
</script>

<template> 
<!-- recheck this v if implementations  -->

<div class="container" v-if="credential_store.getUserRole() === 'company'">

  <div v-for="drive in filteredDrives" :key="drive.id" class="card mb-4">

    <div class="card-body">

      <h4>{{ drive.job_title }}</h4>

      <p><strong>Company:</strong> {{ drive.company_name }}</p>
      <p><strong>Salary:</strong> {{ drive.salary }}</p>
      <p><strong>Status:</strong> {{ drive.status }}</p>

      <RouterLink
        :to="`/drives/${drive.id}`"
        class="btn btn-primary btn-sm"
      >
        Edit
      </RouterLink>

      <hr>

      <h5>Applications</h5>

      <hr>

<h5>Pending</h5>
<table class="table table-sm table-warning">
  <thead>
    <tr>
      <th>Student</th>
      <th>CGPA</th>
      <th>Status</th>
      <th>View</th>
    </tr>
  </thead>
  <tbody>
    <tr v-for="application in getApplicationsByStatus(drive.id,'Pending')" :key="application.id">
      <td>{{ application.student.name }}</td>
      <td>{{ application.student.cgpa }}</td>
      <td>{{ application.approval_status }}</td>
      <td>
        <RouterLink
          :to="`/applications/${application.id}`"
          class="btn btn-sm btn-secondary"
        >
          View
        </RouterLink>
      </td>
    </tr>
  </tbody>
</table>

<h5>Shortlisted</h5>
<table class="table table-sm table-primary">
  <thead>
    <tr>
      <th>Student</th>
      <th>CGPA</th>
      <th>Status</th>
      <th>View</th>
    </tr>
  </thead>
  <tbody>
    <tr v-for="application in getApplicationsByStatus(drive.id,'Shortlisted')" :key="application.id">
      <td>{{ application.student.name }}</td>
      <td>{{ application.student.cgpa }}</td>
      <td>{{ application.approval_status }}</td>
      <td>
        <RouterLink
          :to="`/applications/${application.id}`"
          class="btn btn-sm btn-secondary"
        >
          View
        </RouterLink>
      </td>
    </tr>
  </tbody>
</table>

<h5>Rejected</h5>
<table class="table table-sm table-danger">
  <thead>
    <tr>
      <th>Student</th>
      <th>CGPA</th>
      <th>Status</th>
      <th>View</th>
    </tr>
  </thead>
  <tbody>
    <tr v-for="application in getApplicationsByStatus(drive.id,'Rejected')" :key="application.id">
      <td>{{ application.student.name }}</td>
      <td>{{ application.student.cgpa }}</td>
      <td>{{ application.approval_status }}</td>
      <td>
        <RouterLink
          :to="`/applications/${application.id}`"
          class="btn btn-sm btn-secondary"
        >
          View
        </RouterLink>
      </td>
    </tr>
  </tbody>
</table>

<h5>Selected</h5>
<table class="table table-sm table-success">
  <thead>
    <tr>
      <th>Student</th>
      <th>CGPA</th>
      <th>Status</th>
      <th>View</th>
    </tr>
  </thead>
        <tbody>
          <tr v-for="application in getApplicationsByStatus(drive.id,'Selected')" :key="application.id">
            <td>{{ application.student.name }}</td>
            <td>{{ application.student.cgpa }}</td>
            <td>{{ application.approval_status }}</td>
            <td>
              <RouterLink
                :to="`/applications/${application.id}`"
                class="btn btn-sm btn-secondary"
              >
                View
              </RouterLink>
            </td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</div>

  <div v-else-if="credential_store.getUserRole() === 'admin'">
    <div class="container-fluid">
      <table class="table table-striped">
        <thead>
          <tr>
            <th>Name</th>
            <th>Description</th>
            <th >Company</th>
            <th>Actions</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="drive in filteredDrives" :key="drive.id">
            <td>{{ drive.job_title }}</td>
            <td>{{ drive.description }}</td>
            <td >
              {{ drive.company_name }}
            </td>
            <td>              
              <RouterLink v-if="credential_store.getUserRole() === 'company'" :to="`/drives/${drive.id}`" class="btn btn-danger btn-sm">
                Edit
              </RouterLink>
              <RouterLink v-if="credential_store.getUserRole() === 'admin'" :to="`/drives/${drive.id}`" class="btn btn-primary btn-sm">
                Edit
              </RouterLink>
              <RouterLink v-if="credential_store.getUserRole() === 'student'" :to="`/drives/${drive.id}`" class="btn btn-primary btn-sm">
                View
              </RouterLink>
            </td>

          </tr>
        </tbody>
      </table>
    </div>
  </div>

  <div v-else-if="credential_store.getUserRole() === 'student'">
    <div>
      <h3>Available Drives</h3>
      <div class="container-fluid">
      <table class="table table-striped">
        <thead>
          <tr>
            <th>Name</th>
            <th>Description</th>
            <th >Company</th>
            <th>Actions</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="drive in availableDrives" :key="drive.id">
            <td>{{ drive.job_title }}</td>
            <td>{{ drive.description }}</td>
            <td >
              {{ drive.company_name }}
            </td>
            <td>              
              <RouterLink v-if="credential_store.getUserRole() === 'student'" :to="`/drives/${drive.id}`" class="btn btn-primary btn-sm">
                View
              </RouterLink>
            </td>

          </tr>
        </tbody>
      </table>
    </div>
  </div>
  </div>
  <!-- <div>
    <h3>Applied Drives</h3>
        <div class="container-fluid">
      <table class="table table-striped">
        <thead>
          <tr>
            <th>Name</th>
            <th>Description</th>
            <th >Company</th>
            <th>Actions</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="drive in appliedDrives" :key="drive.id">
            <td>{{ drive.job_title }}</td>
            <td>{{ drive.description }}</td>
            <td >
              {{ drive.company_name }}
            </td>
            <td>              
              <RouterLink v-if="credential_store.getUserRole() === 'student'" :to="`/drives/${drive.id}`" class="btn btn-primary btn-sm">
                View
              </RouterLink>
            </td>

          </tr>
        </tbody>
      </table>
    </div>
  </div> -->
</template>