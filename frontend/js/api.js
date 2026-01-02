const API_BASE = window.location.hostname === '127.0.0.1' || window.location.hostname === 'localhost'
    ? `http://${window.location.hostname}:8080`
    : 'http://192.168.1.148:8080';

const API_URL = `${API_BASE}/api/v1`;

const api = {
    async signup(userData) {
        console.log("Attempting signup at:", `${API_URL}/auth/signup`);
        try {
            const res = await fetch(`${API_URL}/auth/signup`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(userData)
            });
            console.log("Response status:", res.status);
            return await res.json();
        } catch (err) {
            console.error("Fetch error during signup:", err);
            throw err;
        }
    },

    async login(username, password) {
        const params = new URLSearchParams();
        params.append('username', username);
        params.append('password', password);

        const res = await fetch(`${API_URL}/auth/login`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
            body: params
        });
        const data = await res.json();
        if (data.access_token) {
            localStorage.setItem('access_token', data.access_token);
            localStorage.setItem('refresh_token', data.refresh_token);
        }
        return data;
    },

    async getMe() {
        const token = localStorage.getItem('access_token');
        const res = await fetch(`${API_URL}/auth/me`, {
            headers: { 'Authorization': `Bearer ${token}` }
        });
        return await res.json();
    },

    async getRestaurants() {
        const res = await fetch(`${API_URL}/restaurants/`);
        return await res.json();
    },

    async getRestaurantDetails(id) {
        const res = await fetch(`${API_URL}/restaurants/${id}`);
        return await res.json();
    },

    async placeOrder(orderData) {
        const token = localStorage.getItem('access_token');
        const res = await fetch(`${API_URL}/orders/`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${token}`
            },
            body: JSON.stringify(orderData)
        });
        return await res.json();
    },

    async getAnalytics(type) {
        const token = localStorage.getItem('access_token');
        const res = await fetch(`${API_URL}/analytics/${type}`, {
            headers: { 'Authorization': `Bearer ${token}` }
        });
        return await res.json();
    },

    async updateProfile(updates) {
        const token = localStorage.getItem('access_token');
        const res = await fetch(`${API_URL}/auth/update-profile`, {
            method: 'PATCH',
            headers: {
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${token}`
            },
            body: JSON.stringify(updates)
        });
        return res;
    },

    async getOrders() {
        const token = localStorage.getItem('access_token');
        const res = await fetch(`${API_URL}/orders/`, {
            headers: { 'Authorization': `Bearer ${token}` }
        });
        return await res.json();
    },

    async getMyDeliveries() {
        const token = localStorage.getItem('access_token');
        const res = await fetch(`${API_URL}/deliveries/my-deliveries`, {
            headers: { 'Authorization': `Bearer ${token}` }
        });
        return await res.json();
    },

    async updateDeliveryStatus(id, status) {
        const token = localStorage.getItem('access_token');
        const res = await fetch(`${API_URL}/deliveries/${id}/${status}`, {
            method: 'PATCH',
            headers: { 'Authorization': `Bearer ${token}` }
        });
        return res;
    },

    logout() {
        localStorage.removeItem('access_token');
        localStorage.removeItem('refresh_token');
        const isSubDir = window.location.pathname.includes('/auth/');
        window.location.href = isSubDir ? '../index.html' : 'index.html';
    }
};

export default api;
