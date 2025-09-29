/*!
 * Smooth Page Loader
 * Membuat semua element slide bareng tanpa delay
 */
(function() {
    'use strict';
    
    class SmoothPageLoader {
        constructor() {
            this.isLoaded = false;
            this.loadStartTime = Date.now();
            this.init();
        }
        
        init() {
            // Prevent multiple initializations
            if (this.isLoaded) return;
            
            // Setup load handlers
            this.setupLoadHandlers();
            
            // Setup smooth interactions
            this.setupSmoothInteractions();
            
            // Setup image loading
            this.setupImageLoading();
            
            // Setup form enhancements
            this.setupFormEnhancements();
        }
        
        setupLoadHandlers() {
            const showPage = () => {
                // Minimum loading time untuk smooth experience (100ms)
                const elapsed = Date.now() - this.loadStartTime;
                const minTime = 100;
                const delay = Math.max(0, minTime - elapsed);
                
                setTimeout(() => {
                    requestAnimationFrame(() => {
                        document.body.classList.add('page-loaded');
                        this.isLoaded = true;
                        console.log('🚀 Page loaded smoothly');
                    });
                }, delay);
            };
            
            // Check current state
            if (document.readyState === 'complete') {
                showPage();
            } else if (document.readyState === 'interactive') {
                // DOM ready but resources might still be loading
                setTimeout(showPage, 50);
            } else {
                // Wait for full load
                window.addEventListener('load', showPage);
                
                // Fallback untuk slow connections
                document.addEventListener('DOMContentLoaded', () => {
                    if (!this.isLoaded) {
                        setTimeout(showPage, 500);
                    }
                });
            }
            
            // Handle back/forward navigation
            window.addEventListener('pageshow', (event) => {
                if (event.persisted) {
                    // Page restored from bfcache
                    document.body.classList.add('page-loaded');
                    this.isLoaded = true;
                }
            });
            
            // Clean up sebelum unload
            window.addEventListener('beforeunload', () => {
                document.body.style.opacity = '0.8';
            });
        }
        
        setupSmoothInteractions() {
            // Smooth anchor links
            document.addEventListener('click', (e) => {
                const link = e.target.closest('a[href^="#"]');
                if (link && link.getAttribute('href').length > 1) {
                    e.preventDefault();
                    const target = document.querySelector(link.getAttribute('href'));
                    if (target) {
                        target.scrollIntoView({
                            behavior: 'smooth',
                            block: 'start'
                        });
                        
                        // Update URL without jumping
                        history.pushState(null, null, link.getAttribute('href'));
                    }
                }
            });
            
            // Smooth form submission loading states
            document.addEventListener('submit', (e) => {
                const form = e.target;
                const submitBtn = form.querySelector('button[type="submit"], input[type="submit"]');
                
                if (submitBtn && !form.hasAttribute('data-no-loading')) {
                    setTimeout(() => {
                        submitBtn.classList.add('loading');
                        submitBtn.disabled = true;
                    }, 50);
                }
            });
            
            // Smooth navigation dengan slight fade
            document.addEventListener('click', (e) => {
                const link = e.target.closest('a[href^="/"]');
                if (link && !link.hasAttribute('target') && !link.hasAttribute('download')) {
                    // Small fade untuk feedback
                    document.body.style.opacity = '0.95';
                }
            });
        }
        
        setupImageLoading() {
            // Progressive image loading
            const images = document.querySelectorAll('img');
            images.forEach(img => {
                if (img.complete) {
                    img.classList.add('loaded');
                } else {
                    img.addEventListener('load', () => {
                        img.classList.add('loaded');
                    });
                    
                    img.addEventListener('error', () => {
                        img.style.opacity = '0.5';
                        console.warn('Image failed to load:', img.src);
                    });
                }
            });
        }
        
        setupFormEnhancements() {
            // Auto-resize textareas
            const textareas = document.querySelectorAll('textarea');
            textareas.forEach(textarea => {
                const resize = () => {
                    textarea.style.height = 'auto';
                    textarea.style.height = (textarea.scrollHeight) + 'px';
                };
                
                textarea.addEventListener('input', resize);
                textarea.addEventListener('focus', resize);
                
                // Initial resize
                if (textarea.value) {
                    resize();
                }
            });
            
            // Enhanced focus states
            const focusElements = document.querySelectorAll('input, textarea, select, .form-control');
            focusElements.forEach(element => {
                element.addEventListener('focus', () => {
                    element.parentElement?.classList.add('focused');
                });
                
                element.addEventListener('blur', () => {
                    element.parentElement?.classList.remove('focused');
                });
            });
        }
    }
    
    // Initialize when DOM is ready
    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', () => new SmoothPageLoader());
    } else {
        new SmoothPageLoader();
    }
    
    // Global helper functions
    window.smoothTransitions = {
        // Manual trigger untuk show page
        showPage: function() {
            document.body.classList.add('page-loaded');
        },
        
        // Hide page untuk custom navigation
        hidePage: function() {
            document.body.classList.remove('page-loaded');
        },
        
        // Smooth scroll ke element
        scrollTo: function(element) {
            if (typeof element === 'string') {
                element = document.querySelector(element);
            }
            if (element) {
                element.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        }
    };
    
})();
