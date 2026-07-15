<script setup>
import { RouterLink} from 'vue-router'
import { useCredentialStore } from '@/stores/auth';
import { useStudentStore } from '@/stores/student';
import { onMounted, ref,defineProps,computed } from 'vue';

const props = defineProps(['searchQuery'])

const credential_store = useCredentialStore();
const student_store = useStudentStore();
const students = ref([]);


onMounted(async () => {
    if (credential_store.getUserRole() === 'admin') {
        try {
            students.value = await student_store.getStudents();
        } catch (errorMessage) {
            console.error(errorMessage);            
        }
    }
     
});

const filteredStudents = computed(() =>
  students.value.filter(student =>
    student.name.toLowerCase().includes(props.searchQuery.toLowerCase()) ||
    String(student.student_id).includes(props.searchQuery) ||
    String(student.contact).includes(props.searchQuery)
  )
)


</script>

<template>  
  <div>
    <div class="container-fluid">
      <table class="table table-striped">
        <thead>
          <tr>
            <th>Name</th>
            <th>Description</th>
            <th>Actions</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="student in filteredStudents" :key="student.id">
            <td>{{ student.name }}</td>
            <td>{{ student.description }}</td>
            <td>
              <RouterLink :to="`/students/${student.id}`" class="btn btn-primary btn-sm">View/Edit</RouterLink>
            </td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>