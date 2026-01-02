import api from './api.js';

const getPath = (page) => {
    const isSubDir = window.location.pathname.includes('/auth/');
    return isSubDir ? `../${page}` : page;
};

export const initNavbar = async () => {
    const navLinks = document.getElementById('navLinks');
    const token = localStorage.getItem('access_token');

    if (!navLinks) return;

    // Show common links
    let html = `<a href="${getPath('index.html')}">Home</a>`;

    // Always try to fetch user (auto-login mode)
    try {
        const user = await api.getMe();
        if (user && user.username) {
            html += `
                <a href="${getPath('orders.html')}">My Orders</a>
                <a href="${getPath('profile.html')}">Profile</a>
                ${user.role === 'admin' ? `<a href="${getPath('analytics.html')}">Analytics</a>` : ''}
                ${user.role === 'delivery_partner' ? `<a href="${getPath('delivery.html')}">Delivery Dashboard</a>` : ''}
                <span style="color: var(--primary); font-weight: 600; margin-left: 10px;">Hi, ${user.full_name || user.username}</span>
                <a href="#" id="logoutBtn" style="color: var(--text-muted); margin-left: 10px;">Logout</a>
            `;

            navLinks.innerHTML = html;

            document.getElementById('logoutBtn').onclick = (e) => {
                e.preventDefault();
                api.logout();
                window.location.href = getPath('index.html');
            };
        } else {
            showDefaultNav(navLinks);
        }
    } catch (e) {
        console.error("Auth check failed or backend unavailable", e);
        // showDefaultNav(navLinks); // Optional: show default nav if backend fails
        // For now, if getMe fails, we assume not logged in (or backend down)
        showDefaultNav(navLinks);
    }
};

const showDefaultNav = (container) => {
    container.innerHTML = `
        <a href="${getPath('index.html')}">Home</a>
        <a href="${getPath('auth/login.html')}" class="${window.location.pathname.includes('login.html') ? 'hide' : 'btn-primary'}">Login</a>
        <a href="${getPath('auth/register.html')}" style="margin-left: 10px;" class="${window.location.pathname.includes('register.html') ? 'hide' : ''}">Sign Up</a>
    `;
};

// Auto-init if we find the element
document.addEventListener('DOMContentLoaded', initNavbar);
