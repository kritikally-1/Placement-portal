import { createRouter, createWebHistory } from 'vue-router'
import HomeView from '../views/HomeView.vue'
import LoginView from '../views/LoginView.vue'
import RegisterView from '../views/RegisterView.vue'
import ApplicationDetails from '@/components/ApplicationDetails.vue'
import DriveDetail from '@/components/DriveDetails.vue'
import CompanyDetails from '@/components/CompanyDetails.vue'
import StudentDetails from '@/components/StudentDetails.vue'
import RegisterCompanyView from '@/views/RegisterCompanyView.vue'
import CreateDriveView from '@/views/CreateDriveView.vue'
import RegisterStudentView from '@/views/RegisterStudentView.vue'
import Applications from '@/components/Applications.vue'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/',
      name: 'home',
      component: HomeView,
    },
    {
      path: '/login',
      name: 'Login',
      component: LoginView,
    },
    {
      path: '/register',
      name: 'Register',
      component: RegisterView,
    },
    {
      path: '/applications/:id',
      name: 'ApplicationDetails',
      component: ApplicationDetails,
    },
    {
      path: '/drives/:id',
      name: 'DriveDetails',
      component: DriveDetail,
    },
    {
      path: '/companies/:id',
      name: 'CompanyDetails',
      component: CompanyDetails,
    },
    {
      path: '/students/:id',
      name: 'StudentDetails',
      component: StudentDetails,
    },
    {
      path: '/company/register',
      name: 'CompanyRegister',
      component: RegisterCompanyView,
    },
    {
      path: '/drives/create',
      name: 'CreateDrive',
      component: CreateDriveView
    },
    {
      path: '/student/register',
      name: 'StudentRegister',
      component: RegisterStudentView
    },
    {
      path: '/applications/history',
      name: 'ApplicationHistory',
      component: Applications
    }

    
  ],
})

export default router
