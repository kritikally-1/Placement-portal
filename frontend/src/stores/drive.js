import { defineStore } from "pinia";
import { useCredentialStore } from "./auth";





export const useDriveStore = defineStore('driveStore', () => {
    const credential_store = useCredentialStore();
    async function getDrives() {
        const response = await fetch('http://127.0.0.1:5000/api/placement_drives', {
            method: 'GET',
            headers: {
                'Content-Type': 'application/json',
                'Authentication-Token': credential_store.getAuthToken(),
            }
        });

        if (!response.ok) {
            throw new Error('Failed to fetch drives');
        }   
        const data = await response.json();
        return data;
    }

    async function getDriveById(driveId) {
        const response = await fetch(`http://127.0.0.1:5000/api/placement_drives/${driveId}`, {
            method: 'GET',
            headers: {
                'Content-Type': 'application/json',
                'Authentication-Token': credential_store.getAuthToken(),
            }
        });

        if (!response.ok) {
            throw new Error('Failed to fetch drive');
        }

        const data = await response.json();
        return data;
    }

    async function getDriveByCompany() {
        const response = await fetch(`http://127.0.0.1:5000/api/placement_drives`, {
            method: 'GET',
            headers: {
                'Content-Type': 'application/json',
                'Authentication-Token': credential_store.getAuthToken(),
            }
        });

        if (!response.ok) {
            throw new Error('Failed to fetch drive');
        }

        const data = await response.json();
        return data;
    }

    async function updateDrive(driveId, payload) {
        const credential_store = useCredentialStore();
        const response = await fetch(`http://127.0.0.1:5000/api/placement_drives/${driveId}`, {
            
            method: 'PUT',
            headers: {
                'Content-Type': 'application/json',
                'Authentication-Token': credential_store.getAuthToken(),
            },
            body: JSON.stringify(payload)
        });

        if (!response.ok) {
            throw new Error('Failed to update drive');
        }

    return await response.json();
    }
    async function deleteDrive(driveId) {
        const credential_store = useCredentialStore();
        const response = await fetch(`http://127.0.0.1:5000/api/placement_drives/${driveId}`, {
            method: "DELETE",
            headers: {
                "Content-Type": "application/json",
                "Authentication-Token": credential_store.getAuthToken()
            }
        })

        if (!response.ok) {
            throw new Error("Failed to delete drive")
        }

        return await response.json()
    }

    async function createDrive(payload){
        const credential_store = useCredentialStore();
        const response = await fetch('http://127.0.0.1:5000/api/placement_drives', {
            method: 'POST',
            headers:{
                'Content-Type':'application/json',
                'Authentication-Token': credential_store.getAuthToken(),
            },
            body: JSON.stringify(payload)
        })

        if(!response.ok){
            throw new Error("Failed to create drive")
        }

        return await response.json()
    }

    

    return { getDrives, getDriveById, getDriveByCompany, updateDrive, deleteDrive, createDrive }

    
});