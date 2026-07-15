import { defineStore } from "pinia";
import { useCredentialStore } from "./auth";






export const useStudentStore = defineStore('studentStore', () => {
    const credential_store = useCredentialStore();
    async function getStudents() {
        const response = await fetch('http://127.0.0.1:5000/api/students', {
            method: 'GET',
            headers: {
                'Content-Type': 'application/json',
                'Authentication-Token': credential_store.getAuthToken(),
            }
        });

        if (!response.ok) {
            throw new Error('Failed to fetch students');
        }   
        const data = await response.json();
        return data;
    }

    async function getStudentById(studentId) {
        const response = await fetch(`http://127.0.0.1:5000/api/students/${studentId}`, {
            method: 'GET',
            headers: {
                'Content-Type': 'application/json',
                'Authentication-Token': credential_store.getAuthToken(),
            }
        });

        if (!response.ok) {
            throw new Error('Failed to fetch student');
        }

        const data = await response.json();
        return data;
    }

    async function updateStudent(studentId, payload) {

        const credential_store = useCredentialStore();

        const response = await fetch(`http://127.0.0.1:5000/api/students/${studentId}`, {
            method: 'PUT',
            headers: {
                'Authentication-Token': credential_store.getAuthToken(),
            },
            body: payload
        });

        if (!response.ok) {
            throw new Error('Failed to update student');
        }

        const data = await response.json();
        return data;
    }
    async function getMyStudent() {
        const credential_store = useCredentialStore();

        const response = await fetch('http://127.0.0.1:5000/api/student/me', {
            method: 'GET',
            headers: {
                'Content-Type': 'application/json',
                'Authentication-Token': credential_store.getAuthToken(),
            }
        })
        if (!response.ok) {
            throw new Error('Failed to fetch student profile')
        }

        return await response.json()
    }
    async function createStudent(payload) {

        const credential_store = useCredentialStore()

        const response = await fetch('http://127.0.0.1:5000/api/students', {
            method: 'POST',
            headers: {
                'Authentication-Token': credential_store.getAuthToken(),
            },
            body: payload
        })

        if (!response.ok) {
            throw new Error("Failed to create student profile")
        }

        return await response.json()
    }
        

    return { getStudents, getStudentById, updateStudent, getMyStudent, createStudent }
    
});