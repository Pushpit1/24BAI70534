// Basic interactivity can be added here
document.addEventListener('DOMContentLoaded', () => {
    console.log('Job Portal Loaded');

    // Future: Add mobile menu toggle logic here
    // const menuBtn = document.querySelector('.menu-btn');
    // const navLinks = document.querySelector('.nav-links');
    // if(menuBtn) {
    //     menuBtn.addEventListener('click', () => {
    //         navLinks.classList.toggle('active');
    //     });
    // Application Form Handling
    const appForm = document.getElementById('applicationForm');
    if (appForm) {
        appForm.addEventListener('submit', (e) => {
            e.preventDefault();
            alert('Application Submitted Successfully!\n\nRedirecting to Home Page...');
            window.location.href = 'index.html';
        });
    }
});
