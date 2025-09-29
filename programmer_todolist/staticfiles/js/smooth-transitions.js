document.addEventListener('DOMContentLoaded', function() {
    // Only run animations once per page load
    let hasAnimated = false;
    
    function initPageTransitions() {
        // Skip if already animated
        if (hasAnimated) return;
        
        // Add loaded class when everything is ready
        window.addEventListener('load', function() {
            setTimeout(() => {
                document.body.classList.add('page-loaded');
                hasAnimated = true;
            }, 100); // Small delay to prevent flash
        });

        // Smooth scroll behavior
        document.documentElement.style.scrollBehavior = 'smooth';
        
        // Handle internal navigation (optional - for SPA-like experience)
        const internalLinks = document.querySelectorAll('a[href^="/"]');
        internalLinks.forEach(link => {
            link.addEventListener('click', function(e) {
                // Add loading state
                document.body.style.transition = 'opacity 0.3s ease';
                document.body.style.opacity = '0.7';
            });
        });
    }
    
    // Initialize transitions
    initPageTransitions();
    
    // Prevent animation on back/forward navigation
    window.addEventListener('pageshow', function(event) {
        if (event.persisted) {
            // Page was restored from cache, skip animation
            document.body.classList.add('page-loaded');
            hasAnimated = true;
        }
    });
    
    // Clean up before page unload
    window.addEventListener('beforeunload', function() {
        document.body.classList.remove('page-loaded');
    });
});

// Intersection Observer for scroll-triggered animations
const observeElements = () => {
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.style.animationPlayState = 'running';
                observer.unobserve(entry.target);
            }
        });
    }, {
        threshold: 0.1,
        rootMargin: '50px'
    });

    // Observe elements that should animate on scroll
    document.querySelectorAll('.fade-in-content, .card').forEach(el => {
        el.style.animationPlayState = 'paused';
        observer.observe(el);
    });
};

// Run observer after DOM is loaded
document.addEventListener('DOMContentLoaded', observeElements);
