import { defineStore } from "pinia";
import { useCredentialStore } from "./auth";






export const useCompanyStore = defineStore('companyStore', () => {
    const credential_store = useCredentialStore();

    async function getCompanies() {
        const response = await fetch('http://127.0.0.1:5000/api/companies', {
            method: 'GET',
            headers: {
                'Content-Type': 'application/json',
                'Authentication-Token': credential_store.getAuthToken(),
            }
        });

        if (!response.ok) {
            throw new Error('Failed to fetch companies');
        }   
        const data = await response.json();
        return data;
    }

    async function getCompanyById(companyId) {
        const response = await fetch(`http://127.0.0.1:5000/api/companies/${companyId}`, {
            method: 'GET',
            headers: {
                'Content-Type': 'application/json',
                'Authentication-Token': credential_store.getAuthToken(),
            }
        });

        if (!response.ok) {
            throw new Error('Failed to fetch company');
        }

        const data = await response.json();
        return data;
    }

    async function updateCompany(companyId, payload) {
    const response = await fetch(`http://127.0.0.1:5000/api/companies/${companyId}`, {
        method: 'PUT',
        headers: {
            'Content-Type': 'application/json',
            'Authentication-Token': credential_store.getAuthToken(),
        },
        body: JSON.stringify(payload)
    })

    if (!response.ok) {
        throw new Error('Failed to update company')
    }

    return await response.json()
}

    async function deleteCompany(companyId) {
        const credential_store = useCredentialStore();

        const response = await fetch(`http://127.0.0.1:5000/api/companies/${companyId}`, {
            method: "DELETE",
            headers: {
                "Content-Type": "application/json",
                "Authentication-Token": credential_store.getAuthToken()
            }
        })

        if (!response.ok) {
            throw new Error("Failed to delete company")
        }

        return await response.json()
    }

    async function createCompany(payload) {
        const credential_store = useCredentialStore();

        const response = await fetch('http://127.0.0.1:5000/api/companies', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'Authentication-Token': credential_store.getAuthToken(),
            },
            body: JSON.stringify(payload)
        })

        if (!response.ok) {
            throw new Error("Failed to create company profile")
        }

        return await response.json()
    }

    async function getMyCompany() {
        const credential_store = useCredentialStore();

        const response = await fetch('http://127.0.0.1:5000/api/company/me', {
            method: 'GET',
            headers: {
                'Content-Type': 'application/json',
                'Authentication-Token': credential_store.getAuthToken(),
            }
        })

        if (!response.ok) {
            throw new Error('Failed to fetch company profile')
        }

        return await response.json()
    }



    return { getCompanies, getCompanyById, updateCompany, deleteCompany, createCompany, getMyCompany }

    
});