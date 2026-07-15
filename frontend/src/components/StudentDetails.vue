<script setup>
import { useRoute } from 'vue-router'
import { ref, onMounted, computed } from 'vue'
import { useStudentStore } from '@/stores/student'
import { useCredentialStore } from '@/stores/auth';

const route = useRoute()
const credential_store = useCredentialStore();
const student_store = useStudentStore();

const student = ref()
const userRole = computed(() => credential_store.getUserRole());



onMounted(async () => {
  student.value = await student_store.getStudentById(route.params.id)
  
})

async function toggleStudentStatus() {

  const newStatus = student.value.active_status ? false : true

  await student_store.updateStudent(student.value.id, {
    active_status: newStatus
  })

  student.value = await student_store.getStudentById(route.params.id)
}
</script>

<template>
    <div v-if="student">
    <h3>Student Details</h3>

    <p><strong>Name:</strong> {{ student.name }}</p>
    <p><strong>CGPA:</strong> {{ student.cgpa }}</p>
    <p><strong>Skills:</strong> {{ student.skills }}</p>
    <p><strong>About:</strong> {{ student.about }}</p>
    <p><strong>Resume Link:</strong> {{ student.resume_link }}</p>
    <p><strong>Blacklist:</strong> {{ student.active_status ? "No" : "Yes" }}</p>
    </div>
    <div v-if="userRole === 'admin'">

      <button
        v-if="student?.active_status"
        class="btn btn-danger btn-sm"
        @click="toggleStudentStatus"
      >
        Blacklist Student
      </button>

      <button
        v-if="!student?.active_status"
        class="btn btn-success btn-sm"
        @click="toggleStudentStatus"
      >
        Remove Blacklist
      </button>

    </div>

    <RouterLink :to="`/`" class="btn btn-primary btn-sm">Dashboard</RouterLink>
</template>