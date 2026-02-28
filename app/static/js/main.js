// ---------- THEME SWITCHER ----------
function setTheme(theme) {
    document.body.classList.remove('dark-mode', 'dark-blue-mode');
    
    if (theme === 'dark') {
        document.body.classList.add('dark-mode');
    } else if (theme === 'dark-blue') {
        document.body.classList.add('dark-blue-mode');
    }
    
    // update active state of buttons
    document.querySelectorAll('.theme-btn').forEach(btn => {
        if (btn.dataset.theme === theme) {
            btn.classList.add('active');
        } else {
            btn.classList.remove('active');
        }
    });

    localStorage.setItem('preferredTheme', theme);
}

// attach event listeners
document.querySelectorAll('.theme-btn').forEach(btn => {
    btn.addEventListener('click', function() {
        setTheme(this.dataset.theme);
    });
});

// ---------- AOS INITIALIZATION ----------
AOS.init({
    duration: 800,
    once: true,
    offset: 120,
    easing: 'ease-in-out'
});

// ---------- GLOBAL LANGUAGE TOGGLE (enhanced) ----------
function setLanguage(lang) {
    // update label in compact toggle
    const langLabel = document.getElementById('activeLangLabel');
    if (langLabel) {
        langLabel.innerText = lang === 'som' ? 'SO' : 'EN';
    }

    // show/hide content with smooth fade
    const somaliElements = document.querySelectorAll('.lang-som');
    const englishElements = document.querySelectorAll('.lang-eng');

    const duration = 200; // ms

    if (lang === 'som') {
        englishElements.forEach(el => {
            el.style.opacity = '0';
            setTimeout(() => {
                el.style.display = 'none';
                somaliElements.forEach(sEl => {
                    sEl.style.display = '';
                    setTimeout(() => sEl.style.opacity = '1', 10);
                });
            }, duration);
        });
    } else {
        somaliElements.forEach(el => {
            el.style.opacity = '0';
            setTimeout(() => {
                el.style.display = 'none';
                englishElements.forEach(eEl => {
                    eEl.style.display = '';
                    setTimeout(() => eEl.style.opacity = '1', 10);
                });
            }, duration);
        });
    }

    localStorage.setItem('preferredLang', lang);
}

// attach event listener to compact toggle
const mainLangToggle = document.getElementById('mainLangToggle');
if (mainLangToggle) {
    mainLangToggle.addEventListener('click', function() {
        const currentLang = localStorage.getItem('preferredLang') || 'som';
        const newLang = currentLang === 'som' ? 'eng' : 'som';
        setLanguage(newLang);
    });
}

// story page specific toggle button
const storyToggleBtn = document.getElementById('storyLangToggle');
if (storyToggleBtn) {
    storyToggleBtn.addEventListener('click', function() {
        const currentLang = localStorage.getItem('preferredLang') || 'som';
        const newLang = currentLang === 'som' ? 'eng' : 'som';
        setLanguage(newLang);
        
        // Update toggle button labels inside it
        const labels = this.querySelectorAll('span');
        labels.forEach(label => {
            if (label.classList.contains('lang-' + newLang)) {
                label.style.display = 'none';
            } else {
                label.style.display = 'inline';
            }
        });
    });
}

// Navigation is now handled by standard scrolling.

// initial language
document.addEventListener('DOMContentLoaded', function() {
    const savedLang = localStorage.getItem('preferredLang') || 'som';
    setLanguage(savedLang);
    
    const savedTheme = localStorage.getItem('preferredTheme') || 'dark-blue';
    setTheme(savedTheme);
});

// ---------- RANDOM STORY BUTTON ----------
const randomBtn = document.getElementById('randomStoryBtn');
if (randomBtn) {
    randomBtn.addEventListener('click', function(e) {
        e.preventDefault();
        fetch('/random-story')
            .then(res => res.json())
            .then(data => {
                // smooth page transition
                document.body.style.opacity = '0';
                document.body.style.transition = 'opacity 0.3s';
                setTimeout(() => {
                    window.location.href = `/story/${data.id}`;
                }, 300);
            })
            .catch(err => console.error('Random story error:', err));
    });
}

// ---------- SMOOTH PAGE TRANSITIONS (internal links) ----------
document.addEventListener('click', function(e) {
    const link = e.target.closest('a');
    if (!link) return;
    
    const href = link.getAttribute('href');
    // only internal links, exclude external, anchors, javascript, etc.
    if (href && href.startsWith('/') && !href.startsWith('#') && !href.startsWith('javascript')) {
        e.preventDefault();
        document.body.style.opacity = '0';
        document.body.style.transition = 'opacity 0.25s';
        setTimeout(() => {
            window.location.href = href;
        }, 250);
    }
});

// restore opacity on page load
window.addEventListener('pageshow', function() {
    document.body.style.opacity = '1';
    document.body.style.transition = 'opacity 0.3s';
});

// ---------- SMOOTH SCROLL FOR ANCHOR LINKS ----------
document.querySelectorAll('.smooth-scroll').forEach(anchor => {
    anchor.addEventListener('click', function(e) {
        e.preventDefault();
        const targetId = this.getAttribute('href');
        if (targetId === '#') return;
        const target = document.querySelector(targetId);
        if (target) {
            target.scrollIntoView({ behavior: 'smooth' });
        }
    });
});

// ---------- INTERACTIVE FEATURES (Favorites, Save, Download) ----------
document.addEventListener('DOMContentLoaded', function() {
    initSocialInteractions();
});

function initSocialInteractions() {
    let favorites = JSON.parse(localStorage.getItem('sheekeeye_favorites') || '[]').filter(id => id && id !== 'null');
    let savedStories = JSON.parse(localStorage.getItem('sheekeeye_saved') || '[]').filter(id => id && id !== 'null');

    function updateSocialUI() {
        // Update Favorites
        document.querySelectorAll('.fav-btn').forEach(btn => {
            const id = btn.dataset.id;
            if (favorites.includes(id)) {
                btn.classList.add('active');
                btn.querySelector('i').className = 'fas fa-heart';
            } else {
                btn.classList.remove('active');
                btn.querySelector('i').className = 'far fa-heart';
            }
        });

        // Update Saved
        document.querySelectorAll('.save-btn').forEach(btn => {
            const id = btn.dataset.id;
            if (savedStories.includes(id)) {
                btn.classList.add('active');
                btn.querySelector('i').className = 'fas fa-bookmark';
            } else {
                btn.classList.remove('active');
                btn.querySelector('i').className = 'far fa-bookmark';
            }
        });

        // Update Navbar Counts
        const favBadge = document.getElementById('favCount');
        const saveBadge = document.getElementById('saveCount');
        if (favBadge) favBadge.innerText = favorites.length;
        if (saveBadge) saveBadge.innerText = savedStories.length;
        
        // Refresh panel if open
        if (document.getElementById('sidePanel').classList.contains('open')) {
            loadCollection(currentPanelType);
        }
    }

    // Toggle Favorite
    document.addEventListener('click', function(e) {
        const btn = e.target.closest('.fav-btn');
        if (!btn) return;
        e.preventDefault();
        e.stopPropagation();
        
        const id = btn.dataset.id;
        if (!id || id === 'null') return;
        
        if (favorites.includes(id)) {
            favorites = favorites.filter(favId => favId !== id);
        } else {
            favorites.push(id);
            showToast(document.querySelector('.lang-option.active')?.dataset.lang === 'som' ? 'Waa lagu daray gabaahyada!' : 'Added to favorites!');
        }
        localStorage.setItem('sheekeeye_favorites', JSON.stringify(favorites));
        updateSocialUI();
    });

    // Toggle Save (Offline)
    document.addEventListener('click', function(e) {
        const btn = e.target.closest('.save-btn');
        if (!btn) return;
        e.preventDefault();
        e.stopPropagation();
        
        const id = btn.dataset.id;
        if (!id || id === 'null') return;
        
        if (savedStories.includes(id)) {
            savedStories = savedStories.filter(sId => sId !== id);
            showToast(document.querySelector('.lang-option.active')?.dataset.lang === 'som' ? 'Waa laga saaray keydka.' : 'Removed from saves.', 'info');
        } else {
            savedStories.push(id);
            showToast(document.querySelector('.lang-option.active')?.dataset.lang === 'som' ? 'Waa la keydiyay!' : 'Story saved!');
        }
        localStorage.setItem('sheekeeye_saved', JSON.stringify(savedStories));
        updateSocialUI();
    });

    // Handle Download (PDF)
    document.addEventListener('click', function(e) {
        const btn = e.target.closest('.download-btn');
        if (!btn) return;
        e.preventDefault();
        e.stopPropagation();
        
        downloadStoryAsPDF(btn.dataset.id);
    });

    // Side Panel Logic
    const sidePanel = document.getElementById('sidePanel');
    const overlay = document.getElementById('panelOverlay');
    let currentPanelType = 'favorites';

    window.openPanel = function(type) {
        currentPanelType = type;
        const activeLang = document.querySelector('.lang-option.active')?.dataset.lang || 'som';
        const titleEl = document.getElementById('panelTitle');
        
        if (type === 'favorites') {
            titleEl.innerHTML = activeLang === 'som' ? 'Gabaahyadaada' : 'Your Favorites';
        } else {
            titleEl.innerHTML = activeLang === 'som' ? 'Keydkaaga' : 'Your Saved Stories';
        }
        
        loadCollection(type);
        sidePanel.classList.add('open');
        overlay.classList.add('active');
    };

    function closePanel() {
        sidePanel.classList.remove('open');
        overlay.classList.remove('active');
    }

    document.getElementById('closePanelBtn')?.addEventListener('click', closePanel);
    overlay?.addEventListener('click', closePanel);

    document.getElementById('viewFavoritesBtn')?.addEventListener('click', () => {
        closeMobileMenu();
        openPanel('favorites');
    });
    document.getElementById('viewSavedBtn')?.addEventListener('click', () => {
        closeMobileMenu();
        openPanel('saved');
    });
    
    // Mobile Menu Toggle
    const mobileMenuBtn = document.getElementById('mobileMenuBtn');
    const navRight = document.getElementById('navRight');
    
    function toggleMobileMenu() {
        navRight?.classList.toggle('active');
        const icon = mobileMenuBtn?.querySelector('i');
        if (navRight?.classList.contains('active')) {
            icon?.classList.replace('fa-bars', 'fa-times');
            closePanel(); // Close side panel if menu opens
        } else {
            icon?.classList.replace('fa-times', 'fa-bars');
        }
    }
    
    function closeMobileMenu() {
        navRight?.classList.remove('active');
        mobileMenuBtn?.querySelector('i')?.classList.replace('fa-times', 'fa-bars');
    }
    
    mobileMenuBtn?.addEventListener('click', (e) => {
        e.stopPropagation();
        toggleMobileMenu();
    });
    
    document.addEventListener('click', (e) => {
        if (navRight?.classList.contains('active') && !navRight.contains(e.target) && !mobileMenuBtn.contains(e.target)) {
            closeMobileMenu();
        }
    });

    function loadCollection(type) {
        const content = document.getElementById('panelContent');
        const items = type === 'favorites' ? favorites : savedStories;
        
        if (items.length === 0) {
            content.innerHTML = `
                <div class="empty-state">
                    <i class="fas fa-layer-group"></i>
                    <p>${document.querySelector('.lang-option.active')?.dataset.lang === 'som' ? 'Wali waxba kuma jiraan.' : 'Nothing here yet.'}</p>
                </div>
            `;
            return;
        }

        // Generate items
        content.innerHTML = '';
        items.forEach(id => {
            // In a real app we'd fetch details, here we try to find the card info if present
            // Or use placeholders if not on page. For this demo, let's assume we can find it
            const card = document.querySelector(`.story-card [data-id="${id}"]`)?.closest('.story-card');
            const activeLang = document.querySelector('.lang-option.active')?.dataset.lang || 'som';
            
            let title = "Story #" + id;
            let img = "https://images.unsplash.com/photo-1544396821-4dd40b938ad3?w=200";
            
            if (card) {
                title = card.querySelector(`h3 .lang-${activeLang}`)?.innerText || title;
                img = card.querySelector('img')?.src || img;
            }

            const itemDiv = document.createElement('div');
            itemDiv.className = 'panel-item';
            itemDiv.innerHTML = `
                <img src="${img}" class="item-img" alt="story">
                <div class="item-info">
                    <h4>${title}</h4>
                    <p><a href="/story/${id}">${activeLang === 'som' ? 'Akhri' : 'Read'}</a></p>
                </div>
                <button class="remove-item-btn" onclick="removeFromCollection('${type}', '${id}')">
                    <i class="fas fa-trash-alt"></i>
                </button>
            `;
            content.appendChild(itemDiv);
        });
    }

    window.removeFromCollection = function(type, id) {
        if (type === 'favorites') {
            favorites = favorites.filter(favId => favId !== id);
            localStorage.setItem('sheekeeye_favorites', JSON.stringify(favorites));
        } else {
            savedStories = savedStories.filter(sId => sId !== id);
            localStorage.setItem('sheekeeye_saved', JSON.stringify(savedStories));
        }
        updateSocialUI();
    };

    updateSocialUI();
}

async function downloadStoryAsPDF(storyId) {
    const { jsPDF } = window.jspdf;
    const doc = new jsPDF();
    
    // If on story detail page, we can grab content directly
    const titleEl = document.querySelector('.story-title');
    const contentEl = document.querySelector('.story-content');
    
    let title = "Sheekeeye Story";
    let bodyText = "";

    if (titleEl && contentEl && window.location.pathname.includes('/story/')) {
        const activeLang = document.querySelector('.lang-option.active')?.dataset.lang || 'som';
        title = titleEl.querySelector(`.lang-${activeLang}`).innerText;
        bodyText = contentEl.querySelector(`.lang-${activeLang}`).innerText;
    } else {
        // On home/search page, we might need to fetch or just use title from card
        const card = document.querySelector(`.story-card [data-id="${storyId}"]`)?.closest('.story-card');
        if (card) {
            const activeLang = document.querySelector('.lang-option.active')?.dataset.lang || 'som';
            title = card.querySelector(`h3 .lang-${activeLang}`).innerText;
            bodyText = "Please visit the story page to download full content.\n\nFadlan booqo bogga sheekada si aad u soo degsato qoraalka oo dhan.";
        }
    }

    doc.setFontSize(22);
    doc.text(title, 20, 30);
    doc.setFontSize(12);
    
    // Split text into lines to fit page
    const splitText = doc.splitTextToSize(bodyText, 170);
    doc.text(splitText, 20, 50);
    
    doc.save(`${title.replace(/\s+/g, '_')}.pdf`);
}

/* ---------- TOAST NOTIFICATIONS ---------- */
function showToast(message, type = 'success') {
    let container = document.getElementById('toast-container');
    if (!container) {
        container = document.createElement('div');
        container.id = 'toast-container';
        document.body.appendChild(container);
    }
    
    const toast = document.createElement('div');
    toast.className = `toast toast-${type}`;
    toast.innerHTML = `
        <div class="toast-content">
            <i class="fas ${type === 'success' ? 'fa-check-circle' : 'fa-exclamation-circle'}"></i>
            <span>${message}</span>
        </div>
    `;
    
    container.appendChild(toast);
    setTimeout(() => toast.classList.add('show'), 10);
    
    setTimeout(() => {
        toast.classList.remove('show');
        setTimeout(() => {
            toast.classList.remove('show');
            setTimeout(() => toast.remove(), 300);
        }, 4000);
    }, 10);
}

// ---------- NEWSLETTER FORM ----------
document.addEventListener('DOMContentLoaded', function() {
    const newsletterForm = document.getElementById('newsletterForm');
    if (newsletterForm) {
        newsletterForm.addEventListener('submit', function(e) {
            e.preventDefault();
            const email = this.querySelector('input[type="email"]').value;
            if (email) {
                const activeLang = document.querySelector('.lang-option.active')?.dataset.lang || 'som';
                const msg = activeLang === 'som' ? 'Mahadsanid! Waad is qortay.' : 'Thank you for subscribing!';
                showToast(msg, 'success');
                this.reset();
            }
        });
    }
});
