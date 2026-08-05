/* ═══════════════════════════════════════════════════════════════════════
   CodeQuest – Client-Side Logic
   XP system, code editor, particles, animations
   ═══════════════════════════════════════════════════════════════════════ */

// ──────────────────────────────────────────────────────────────────────
// XP & Level System (localStorage-based)
// ──────────────────────────────────────────────────────────────────────

const XP_PER_LEVEL = 100;

const GameState = {
    getXP() {
        return parseInt(localStorage.getItem('cq_xp') || '0', 10);
    },

    setXP(xp) {
        localStorage.setItem('cq_xp', xp.toString());
    },

    addXP(amount) {
        const newXP = this.getXP() + amount;
        this.setXP(newXP);
        return newXP;
    },

    getLevel() {
        return Math.floor(this.getXP() / XP_PER_LEVEL) + 1;
    },

    getXPInCurrentLevel() {
        return this.getXP() % XP_PER_LEVEL;
    },

    getXPProgress() {
        return (this.getXPInCurrentLevel() / XP_PER_LEVEL) * 100;
    },

    getCompletedChallenges() {
        const data = localStorage.getItem('cq_completed');
        return data ? JSON.parse(data) : [];
    },

    markCompleted(challengeId) {
        const completed = this.getCompletedChallenges();
        if (!completed.includes(challengeId)) {
            completed.push(challengeId);
            localStorage.setItem('cq_completed', JSON.stringify(completed));
        }
    },

    isCompleted(challengeId) {
        return this.getCompletedChallenges().includes(challengeId);
    },

    getStreak() {
        return parseInt(localStorage.getItem('cq_streak') || '0', 10);
    },

    incrementStreak() {
        const streak = this.getStreak() + 1;
        localStorage.setItem('cq_streak', streak.toString());
        return streak;
    },

    resetStreak() {
        localStorage.setItem('cq_streak', '0');
    }
};


// ──────────────────────────────────────────────────────────────────────
// UI Updates
// ──────────────────────────────────────────────────────────────────────

function updateXPDisplay() {
    const levelEl = document.getElementById('user-level');
    const xpEl = document.getElementById('user-xp');
    const fillEl = document.getElementById('xp-fill');

    if (levelEl) levelEl.textContent = GameState.getLevel();
    if (xpEl) xpEl.textContent = GameState.getXP();
    if (fillEl) fillEl.style.width = GameState.getXPProgress() + '%';
}

// Animate XP gain with counter effect
function animateXPGain(amount) {
    const xpEl = document.getElementById('user-xp');
    if (!xpEl) return;

    const startXP = GameState.getXP() - amount;
    const endXP = GameState.getXP();
    const duration = 800;
    const startTime = performance.now();

    function step(timestamp) {
        const elapsed = timestamp - startTime;
        const progress = Math.min(elapsed / duration, 1);
        // Ease out
        const eased = 1 - Math.pow(1 - progress, 3);
        const current = Math.round(startXP + (endXP - startXP) * eased);

        xpEl.textContent = current;

        if (progress < 1) {
            requestAnimationFrame(step);
        } else {
            updateXPDisplay();
        }
    }

    requestAnimationFrame(step);
}


// ──────────────────────────────────────────────────────────────────────
// Particles Animation (Landing Page)
// ──────────────────────────────────────────────────────────────────────

function initParticles() {
    const canvas = document.getElementById('particles-canvas');
    if (!canvas) return;

    const ctx = canvas.getContext('2d');
    let particles = [];
    let animationId;

    function resize() {
        canvas.width = canvas.offsetWidth * window.devicePixelRatio;
        canvas.height = canvas.offsetHeight * window.devicePixelRatio;
        ctx.scale(window.devicePixelRatio, window.devicePixelRatio);
    }

    resize();
    window.addEventListener('resize', resize);

    // Code snippet particles
    const codeSnippets = [
        'def', 'for', 'if', 'return', 'class', 'import',
        'while', 'print()', 'True', 'False', 'None', 'self',
        '==', '!=', '[]', '{}', '=>', '()', 'len()', 'range()',
        'lambda', 'yield', 'async', 'await', 'try', 'except'
    ];

    const colors = [
        'rgba(0, 212, 255, ',
        'rgba(124, 58, 237, ',
        'rgba(236, 72, 153, ',
        'rgba(16, 185, 129, ',
        'rgba(245, 158, 11, ',
    ];

    class Particle {
        constructor() {
            this.reset();
        }

        reset() {
            const w = canvas.offsetWidth;
            const h = canvas.offsetHeight;
            this.x = Math.random() * w;
            this.y = Math.random() * h;
            this.vx = (Math.random() - 0.5) * 0.3;
            this.vy = (Math.random() - 0.5) * 0.3;
            this.opacity = Math.random() * 0.15 + 0.03;
            this.targetOpacity = this.opacity;
            this.size = Math.random() * 12 + 10;
            this.text = codeSnippets[Math.floor(Math.random() * codeSnippets.length)];
            this.color = colors[Math.floor(Math.random() * colors.length)];
            this.rotation = Math.random() * 0.5 - 0.25;
            this.rotationSpeed = (Math.random() - 0.5) * 0.002;
        }

        update() {
            this.x += this.vx;
            this.y += this.vy;
            this.rotation += this.rotationSpeed;

            // Fade in/out
            this.opacity += (this.targetOpacity - this.opacity) * 0.02;

            // Wrap around
            const w = canvas.offsetWidth;
            const h = canvas.offsetHeight;
            if (this.x < -50) this.x = w + 50;
            if (this.x > w + 50) this.x = -50;
            if (this.y < -50) this.y = h + 50;
            if (this.y > h + 50) this.y = -50;

            // Random opacity fluctuation
            if (Math.random() < 0.005) {
                this.targetOpacity = Math.random() * 0.15 + 0.03;
            }
        }

        draw() {
            ctx.save();
            ctx.translate(this.x, this.y);
            ctx.rotate(this.rotation);
            ctx.font = `${this.size}px 'JetBrains Mono', monospace`;
            ctx.fillStyle = this.color + this.opacity + ')';
            ctx.textAlign = 'center';
            ctx.fillText(this.text, 0, 0);
            ctx.restore();
        }
    }

    // Create particles
    const count = Math.min(Math.floor(canvas.offsetWidth / 40), 40);
    for (let i = 0; i < count; i++) {
        particles.push(new Particle());
    }

    function animate() {
        ctx.clearRect(0, 0, canvas.offsetWidth, canvas.offsetHeight);
        particles.forEach(p => {
            p.update();
            p.draw();
        });
        animationId = requestAnimationFrame(animate);
    }

    animate();

    // Cleanup on page leave
    return () => {
        cancelAnimationFrame(animationId);
        window.removeEventListener('resize', resize);
    };
}


// ──────────────────────────────────────────────────────────────────────
// Challenge Filtering
// ──────────────────────────────────────────────────────────────────────

function initChallengeFilters() {
    const filterBtns = document.querySelectorAll('.filter-btn');
    const cards = document.querySelectorAll('.challenge-card');

    if (!filterBtns.length) return;

    filterBtns.forEach(btn => {
        btn.addEventListener('click', () => {
            const filter = btn.dataset.filter;

            // Update active button
            filterBtns.forEach(b => b.classList.remove('active'));
            btn.classList.add('active');

            // Filter cards with animation
            cards.forEach((card, index) => {
                const difficulty = card.dataset.difficulty;
                const topic = card.dataset.topic;
                const show = filter === 'all' || difficulty === filter || topic === filter;

                if (show) {
                    card.style.display = 'flex';
                    card.style.animation = `fadeInUp 0.4s var(--ease-out) ${index * 0.03}s both`;
                } else {
                    card.style.display = 'none';
                }
            });
        });
    });

    // Mark completed challenges
    const completed = GameState.getCompletedChallenges();
    cards.forEach(card => {
        const id = parseInt(card.dataset.id);
        if (completed.includes(id)) {
            card.classList.add('completed');
            // Add check mark
            const check = document.createElement('div');
            check.className = 'challenge-completed-check';
            check.innerHTML = '✓';
            card.appendChild(check);
        }
    });
}


// ──────────────────────────────────────────────────────────────────────
// Code Editor (Playground)
// ──────────────────────────────────────────────────────────────────────

let editor = null;
let currentChallenge = null;

function initEditor() {
    const editorEl = document.getElementById('code-editor');
    if (!editorEl || typeof CodeMirror === 'undefined') return;

    editor = CodeMirror.fromTextArea(editorEl, {
        mode: 'python',
        theme: 'material-darker',
        lineNumbers: true,
        matchBrackets: true,
        autoCloseBrackets: true,
        indentUnit: 4,
        tabSize: 4,
        indentWithTabs: false,
        lineWrapping: false,
        styleActiveLine: true,
        extraKeys: {
            'Ctrl-Enter': runCode,
            'Cmd-Enter': runCode,
            'Tab': function(cm) {
                cm.replaceSelection('    ', 'end');
            },
            'Ctrl-/': 'toggleComment',
            'Cmd-/': 'toggleComment',
        }
    });

    // Load saved code or starter code
    const challengeData = document.getElementById('challenge-data');
    if (challengeData) {
        currentChallenge = JSON.parse(challengeData.textContent);
        const savedCode = localStorage.getItem('cq_code_' + currentChallenge.id);
        if (savedCode) {
            editor.setValue(savedCode);
        } else {
            editor.setValue(currentChallenge.starter_code);
        }
    }

    // Auto-save code
    editor.on('change', () => {
        if (currentChallenge) {
            localStorage.setItem('cq_code_' + currentChallenge.id, editor.getValue());
        }
    });

    // Focus editor
    setTimeout(() => editor.focus(), 100);
}


// ──────────────────────────────────────────────────────────────────────
// Code Execution
// ──────────────────────────────────────────────────────────────────────

async function runCode() {
    if (!editor || !currentChallenge) return;

    const runBtn = document.getElementById('btn-run');
    const outputBody = document.getElementById('output-body');
    const outputStatus = document.getElementById('output-status');

    // Set running state
    runBtn.classList.add('running');
    outputBody.innerHTML = '<span class="output-info">⏳ Running your code...</span>';
    outputStatus.className = 'output-status';
    outputStatus.textContent = '';

    try {
        const response = await fetch('/api/run', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                code: editor.getValue(),
                challenge_id: currentChallenge.id
            })
        });

        const result = await response.json();
        displayOutput(result);

    } catch (err) {
        outputBody.innerHTML = `<span class="output-error">❌ Network error: ${err.message}</span>`;
        outputStatus.className = 'output-status error';
        outputStatus.textContent = '❌ Error';
    } finally {
        runBtn.classList.remove('running');
    }
}

function displayOutput(result) {
    const outputBody = document.getElementById('output-body');
    const outputStatus = document.getElementById('output-status');

    let html = '';

    if (result.output) {
        const lines = result.output.split('\n');
        lines.forEach(line => {
            html += `<div class="output-line">${escapeHtml(line)}</div>`;
        });
    }

    if (result.error) {
        html += `<div class="output-error">\n${escapeHtml(result.error)}</div>`;
    }

    if (result.passed) {
        html += `<div class="output-success">\n✅ All test cases passed!</div>`;
        outputStatus.className = 'output-status passed';
        outputStatus.textContent = '✅ Passed';

        // Award XP if not already completed
        if (!GameState.isCompleted(currentChallenge.id)) {
            GameState.markCompleted(currentChallenge.id);
            const newXP = GameState.addXP(result.xp);
            GameState.incrementStreak();
            animateXPGain(result.xp);
            showSuccessModal(result.xp);
        }
    } else if (result.success && !result.passed) {
        outputStatus.className = 'output-status failed';
        outputStatus.textContent = '❌ Not Quite';
        GameState.resetStreak();

        if (result.expected) {
            html += `<div class="output-expected">💡 Expected output:\n${escapeHtml(result.expected)}</div>`;
        }
    } else if (!result.success) {
        outputStatus.className = 'output-status error';
        outputStatus.textContent = '❌ Error';
        GameState.resetStreak();
    }

    outputBody.innerHTML = html || '<span class="output-info">No output.</span>';
}


// ──────────────────────────────────────────────────────────────────────
// Success Modal
// ──────────────────────────────────────────────────────────────────────

function showSuccessModal(xp) {
    const modal = document.getElementById('success-modal');
    const xpValue = document.getElementById('modal-xp-value');

    if (!modal) return;

    xpValue.textContent = xp;
    modal.classList.add('visible');

    // Confetti effect
    createConfetti();
}

function closeModal() {
    const modal = document.getElementById('success-modal');
    if (modal) modal.classList.remove('visible');
}

function createConfetti() {
    const colors = ['#00d4ff', '#7c3aed', '#ec4899', '#10b981', '#f59e0b'];
    const container = document.body;

    for (let i = 0; i < 50; i++) {
        const confetti = document.createElement('div');
        confetti.style.cssText = `
            position: fixed;
            top: -10px;
            left: ${Math.random() * 100}%;
            width: ${Math.random() * 8 + 4}px;
            height: ${Math.random() * 8 + 4}px;
            background: ${colors[Math.floor(Math.random() * colors.length)]};
            border-radius: ${Math.random() > 0.5 ? '50%' : '0'};
            z-index: 3000;
            pointer-events: none;
            animation: confettiFall ${Math.random() * 2 + 2}s ${Math.random() * 0.5}s ease-out forwards;
        `;
        container.appendChild(confetti);

        // Cleanup
        setTimeout(() => confetti.remove(), 4000);
    }

    // Add confetti keyframes if not already present
    if (!document.getElementById('confetti-styles')) {
        const style = document.createElement('style');
        style.id = 'confetti-styles';
        style.textContent = `
            @keyframes confettiFall {
                0% {
                    transform: translateY(0) rotate(0deg) scale(1);
                    opacity: 1;
                }
                100% {
                    transform: translateY(100vh) rotate(${Math.random() * 720}deg) scale(0.5);
                    opacity: 0;
                }
            }
        `;
        document.head.appendChild(style);
    }
}


// ──────────────────────────────────────────────────────────────────────
// Hints Toggle
// ──────────────────────────────────────────────────────────────────────

function initHints() {
    const toggle = document.getElementById('hints-toggle');
    const list = document.getElementById('hints-list');

    if (!toggle || !list) return;

    toggle.addEventListener('click', () => {
        toggle.classList.toggle('open');
        list.classList.toggle('visible');
    });
}


// ──────────────────────────────────────────────────────────────────────
// Reset Code
// ──────────────────────────────────────────────────────────────────────

function resetCode() {
    if (!editor || !currentChallenge) return;
    if (confirm('Reset code to starter template?')) {
        editor.setValue(currentChallenge.starter_code);
        localStorage.removeItem('cq_code_' + currentChallenge.id);
    }
}


// ──────────────────────────────────────────────────────────────────────
// Scroll Animations
// ──────────────────────────────────────────────────────────────────────

function initScrollAnimations() {
    const observer = new IntersectionObserver(
        (entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    entry.target.classList.add('animate-in');
                    observer.unobserve(entry.target);
                }
            });
        },
        { threshold: 0.1 }
    );

    document.querySelectorAll('.animate-on-scroll').forEach(el => {
        observer.observe(el);
    });
}


// ──────────────────────────────────────────────────────────────────────
// Navbar Scroll Effect
// ──────────────────────────────────────────────────────────────────────

function initNavbarScroll() {
    const navbar = document.getElementById('navbar');
    if (!navbar) return;

    window.addEventListener('scroll', () => {
        if (window.scrollY > 20) {
            navbar.classList.add('scrolled');
        } else {
            navbar.classList.remove('scrolled');
        }
    });
}


// ──────────────────────────────────────────────────────────────────────
// Stat Counter Animation
// ──────────────────────────────────────────────────────────────────────

function initStatCounters() {
    const counters = document.querySelectorAll('.stat-number');

    const observer = new IntersectionObserver(
        (entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    const el = entry.target;
                    const target = parseInt(el.dataset.target, 10);
                    animateCounter(el, 0, target, 1500);
                    observer.unobserve(el);
                }
            });
        },
        { threshold: 0.5 }
    );

    counters.forEach(c => observer.observe(c));
}

function animateCounter(el, start, end, duration) {
    const startTime = performance.now();
    const suffix = el.dataset.suffix || '';

    function step(timestamp) {
        const elapsed = timestamp - startTime;
        const progress = Math.min(elapsed / duration, 1);
        const eased = 1 - Math.pow(1 - progress, 3);
        const current = Math.round(start + (end - start) * eased);

        el.textContent = current + suffix;

        if (progress < 1) {
            requestAnimationFrame(step);
        }
    }

    requestAnimationFrame(step);
}


// ──────────────────────────────────────────────────────────────────────
// Utility Functions
// ──────────────────────────────────────────────────────────────────────

function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}


// ──────────────────────────────────────────────────────────────────────
// Initialization
// ──────────────────────────────────────────────────────────────────────

document.addEventListener('DOMContentLoaded', () => {
    // Always update XP display
    updateXPDisplay();

    // Init based on page
    initNavbarScroll();
    initParticles();
    initChallengeFilters();
    initEditor();
    initHints();
    initScrollAnimations();
    initStatCounters();
});
