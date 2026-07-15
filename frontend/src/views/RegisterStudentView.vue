<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useStudentStore } from '@/stores/student'
import { useMessageStore } from '@/stores/message'

const router = useRouter()
const student_store = useStudentStore()
const message_store = useMessageStore()

const studentId = ref(null)
const isEdit = ref(false)

const name = ref('')
const cgpa = ref('')
const skills = ref('')
const about = ref('')
const resume_link = ref('')
const resume = ref(null)

function handleResume(event){
  resume.value = event.target.files[0]
}

onMounted(async () => {
  try {
    const data = await student_store.getMyStudent()

    studentId.value = data.student.id
    name.value = data.student.name
    cgpa.value = data.student.cgpa
    skills.value = data.student.skills
    about.value = data.student.about
    resume_link.value = data.student.resume_link

    isEdit.value = true
  } catch {
    isEdit.value = false
  }
})
async function submitProfile(){

  if (!name.value || !cgpa.value) {
    message_store.updateErrorMessage("Name and CGPA are required")
    return
  }

  const formData = new FormData()

  formData.append("name", name.value)
  formData.append("cgpa", cgpa.value)
  formData.append("skills", skills.value)
  formData.append("about", about.value)

  if(resume.value){
    formData.append("resume", resume.value)
  }

  try {

    if(isEdit.value){

      await student_store.updateStudent(studentId.value, formData)

      message_store.updateErrorMessage("Profile updated successfully")

    }else{

      await student_store.createStudent(formData)

      message_store.updateErrorMessage("Student profile created successfully")

    }

    router.push('/')

  } catch (err) {

    message_store.updateErrorMessage(err.message)

  }
}
</script>


<template>

<div class="container mt-4">

<h2>{{ isEdit ? "Update Student Profile" : "Register Student Profile" }}</h2>

<form @submit.prevent="submitProfile">

<div class="mb-3">
<label class="form-label">Name</label>
<input class="form-control" v-model="name">
</div>

<div class="mb-3">
<label class="form-label">CGPA</label>
<input type="number" step="0.01" class="form-control" v-model="cgpa">
</div>

<div class="mb-3">
<label class="form-label">Skills</label>
<input class="form-control" v-model="skills">
</div>

<div class="mb-3">
<label class="form-label">About</label>
<textarea class="form-control" v-model="about"></textarea>
</div>

<div class="mb-3">
<label class="form-label">Upload Resume</label>
<input type="file" class="form-control" @change="handleResume">
</div>

<button class="btn btn-primary">
{{ isEdit ? "Update Profile" : "Create Student Profile" }}
</button>

</form>

</div>

</template>