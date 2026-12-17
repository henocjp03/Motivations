const UI_LABELS = {
    fr: {
        summary: "En résumé",
        refresh: "Nouvelle dose",
        types: { citation: "Citation", histoire: "Histoire", texte: "Texte", photo: "Photo" }
    },
    en: {
        summary: "Key takeaway",
        refresh: "Next dose",
        types: { citation: "Quote", quote: "Quote", histoire: "Story", story: "Story", texte: "Text", text: "Text", photo: "Photo" }
    },
    de: {
        summary: "Kurz gesagt",
        refresh: "Nächste Dosis",
        types: { citation: "Zitat", histoire: "Geschichte", texte: "Text", photo: "Foto" }
    }
};

const card = document.getElementById("motivation-card");
const imageWrapperEl = document.getElementById("image-wrapper");
const imageEl = document.getElementById("content-image");
const codeEl = document.getElementById("content-code");
const typeEl = document.getElementById("content-type");
const titleEl = document.getElementById("content-title");
const bodyEl = document.getElementById("content-body");
const summaryLabelEl = document.getElementById("summary-label");
const summaryEl = document.getElementById("content-summary");
const authorEl = document.getElementById("content-author");
const refreshBtn = document.getElementById("refresh-btn");
const refreshLabelEl = document.getElementById("refresh-label");
const langButtons = document.querySelectorAll(".lang-btn");
const stepLeftEl = document.getElementById("step-fill-left");
const stepRightEl = document.getElementById("step-fill-right");
const sessionCounterEl = document.getElementById("session-counter");
const doseCountEl = document.getElementById("dose-count");

let currentLang = "fr";
let lastCode = null;
let scrambleInterval = null;
let doseNumber = 0;

function animateCode(finalCode) {
    const chars = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789";
    let iteration = 0;

    if (scrambleInterval) clearInterval(scrambleInterval);

    scrambleInterval = setInterval(() => {
        codeEl.textContent = finalCode
            .split("")
            .map((char, index) => {
                if (char === "-") return "-";
                if (index < iteration) return finalCode[index];
                return chars[Math.floor(Math.random() * chars.length)];
            })
            .join("");

        if (iteration >= finalCode.length) {
            clearInterval(scrambleInterval);
        }
        iteration += 0.5;
    }, 30);
}

async function loadRandomContent() {
    card.classList.add("is-loading");

    try {
        if (typeof triggerStepAnimation === "function") {
            triggerStepAnimation();
        }

        const excludeParam = lastCode ? `&exclude=${encodeURIComponent(lastCode)}` : "";
        const response = await fetch(`/api/random?lang=${currentLang}${excludeParam}`);
        if (!response.ok) throw new Error("Erreur API");

        const data = await response.json();
        const labels = UI_LABELS[currentLang];

        summaryLabelEl.textContent = labels.summary;
        refreshLabelEl.textContent = labels.refresh;

        setTimeout(() => {
            animateCode(data.code_unique);
            typeEl.textContent = labels.types[data.type] || data.type;
            titleEl.textContent = data.titre;

            if (data.contenu && data.contenu.trim() !== "") {
                bodyEl.textContent = data.contenu;
                bodyEl.style.display = "block";
            } else {
                bodyEl.textContent = "";
                bodyEl.style.display = "none";
            }

            if (data.image_url && data.image_url.trim() !== "") {
                imageEl.src = data.image_url;
                imageWrapperEl.style.display = "flex";
                card.classList.add("is-photo");
            } else {
                imageEl.src = "";
                imageWrapperEl.style.display = "none";
                card.classList.remove("is-photo");
            }

            summaryEl.textContent = data.resume;
            authorEl.textContent = `— ${data.auteur}`;
            lastCode = data.code_unique;

            card.classList.remove("is-loading");
        }, 460);
    } catch (error) {
        console.error(error);
        titleEl.textContent = "Oups, impossible de charger le contenu.";
        bodyEl.textContent = "Vérifie que ton serveur Flask est bien lancé.";
        card.classList.remove("is-loading");
    }
}

refreshBtn.addEventListener("click", loadRandomContent);

langButtons.forEach((btn) => {
    btn.addEventListener("click", () => {
        const selectedLang = btn.dataset.lang;
        if (selectedLang === currentLang) return;

        currentLang = selectedLang;
        document.documentElement.lang = selectedLang;

        langButtons.forEach((b) => b.classList.remove("active"));
        btn.classList.add("active");

        loadRandomContent();
    });
});

/**
 * Déclenche l'animation "marche" en bas sur les côtés + incrémente le compteur
 */
function triggerStepAnimation() {
    doseNumber += 1;
    if (doseCountEl) {
        doseCountEl.textContent = `DOSE #${String(doseNumber).padStart(2, "0")}`;
    }

    // Relance proprement l'animation CSS sur les deux barres
    [stepLeftEl, stepRightEl].forEach((el) => {
        if (!el) return;
        el.classList.remove("is-stepping");
        void el.offsetWidth; // Force le redémarrage de l'animation
        el.classList.add("is-stepping");
    });

    // Petit rebond du badge central
    if (sessionCounterEl) {
        sessionCounterEl.classList.add("is-bumped");
        setTimeout(() => sessionCounterEl.classList.remove("is-bumped"), 350);
    }
}

loadRandomContent();

// ===== OUVERTURE SMOOTH CENTRALE =====
window.addEventListener("load", () => {
    const preloader = document.getElementById("preloader");

    if (!preloader) {
        document.body.classList.add("is-ready");
        return;
    }

    // Laisse le logo et le halo apparaître calmement (1.15s), puis ouvre vers le site
    setTimeout(() => {
        preloader.classList.add("is-opening");
        document.body.classList.add("is-ready");

        // Nettoie le preloader après le fondu
        setTimeout(() => {
            preloader.remove();
        }, 950);
    }, 1150);
});