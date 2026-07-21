// ======================================
// WANDR AI - Main JavaScript File
// ======================================

// Active Navigation Highlighting
document.querySelectorAll('.nav-link').forEach(link => {
    link.addEventListener('click', (e) => {

        // Remove active class from all links
        document.querySelectorAll('.nav-link').forEach(nav => {
            nav.classList.remove('active');
        });

        // Add active class to clicked link
        e.target.classList.add('active');
    });
});


// ======================================
// Smooth Scroll for Internal Links
// ======================================

document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {

        e.preventDefault();

        const target = document.querySelector(this.getAttribute('href'));

        if (target) {
            target.scrollIntoView({
                behavior: 'smooth'
            });
        }
    });
});


// ======================================
// Navbar Background on Scroll
// ======================================

window.addEventListener('scroll', () => {

    const navbar = document.querySelector('.glass-nav');

    if (!navbar) return;

    if (window.scrollY > 50) {
        navbar.classList.add('scrolled');
    } else {
        navbar.classList.remove('scrolled');
    }
});


// ======================================
// Fade-In Animation on Scroll
// ======================================

const observer = new IntersectionObserver((entries) => {

    entries.forEach(entry => {

        if (entry.isIntersecting) {
            entry.target.classList.add('show');
        }

    });

}, {
    threshold: 0.1
});

document.querySelectorAll('.glass-card, .destination-card').forEach(card => {
    observer.observe(card);
});


// ======================================
// Hero Buttons Loading State Demo
// ======================================

document.querySelectorAll('.btn-gold').forEach(button => {

    button.addEventListener('click', function () {

        const originalText = this.innerHTML;

        this.innerHTML = `
            <span class="spinner-border spinner-border-sm me-2"></span>
            Loading...
        `;

        setTimeout(() => {
            this.innerHTML = originalText;
        }, 1500);

    });

});


// ======================================
// Animated Counter Example
// ======================================

function animateCounter(element, target) {

    let current = 0;

    const increment = target / 100;

    const timer = setInterval(() => {

        current += increment;

        if (current >= target) {
            element.textContent = target;
            clearInterval(timer);
        } else {
            element.textContent = Math.floor(current);
        }

    }, 20);
}


// Example Usage
document.querySelectorAll('[data-counter]').forEach(counter => {

    const value = parseInt(counter.dataset.counter);

    animateCounter(counter, value);

});


// ======================================
// Mobile Menu Close After Click
// ======================================

const navLinks = document.querySelectorAll('.navbar-collapse .nav-link');

navLinks.forEach(link => {

    link.addEventListener('click', () => {

        const navbarCollapse = document.querySelector('.navbar-collapse');

        if (
            navbarCollapse &&
            navbarCollapse.classList.contains('show')
        ) {

            bootstrap.Collapse.getInstance(navbarCollapse)?.hide();

        }

    });

});


// ======================================
// Console Welcome Message
// ======================================

console.log(`
====================================
        WANDR AI
 Luxury Travel Planning Platform
====================================
`);
/* ==================================
PASSWORD SHOW / HIDE
================================== */

function togglePassword(inputId, btnId){

const input = document.getElementById(inputId);

const button = document.getElementById(btnId);

if(!input || !button) return;

button.addEventListener("click",()=>{

if(input.type==="password"){
input.type="text";
}
else{
input.type="password";
}

});
}

togglePassword(
"loginPassword",
"toggleLoginPassword"
);

togglePassword(
"signupPassword",
"toggleSignupPassword"
);

/* ==================================
PASSWORD STRENGTH
================================== */

const passwordInput =
document.getElementById("signupPassword");

if(passwordInput){

passwordInput.addEventListener("input",()=>{

let value=passwordInput.value;

let score=0;

if(value.length>7) score++;
if(/[A-Z]/.test(value)) score++;
if(/[0-9]/.test(value)) score++;
if(/[^A-Za-z0-9]/.test(value)) score++;

const bar =
document.getElementById("strengthBar");

const text =
document.getElementById("strengthText");

const widths=["0%","25%","50%","75%","100%"];

bar.style.width=widths[score];

if(score<=1){
bar.style.background="red";
text.innerText="Weak";
}
else if(score<=3){
bar.style.background="orange";
text.innerText="Medium";
}
else{
bar.style.background="limegreen";
text.innerText="Strong";
}

});

}

/* ==================================
SIGNUP VALIDATION
================================== */

const signupForm =
document.getElementById("signupForm");

if(signupForm){

signupForm.addEventListener("submit",(e)=>{

const pass =
document.getElementById("signupPassword").value;

const confirm =
document.getElementById("confirmPassword").value;

const terms =
document.getElementById("terms").checked;

if(pass!==confirm){

e.preventDefault();

alert("Passwords do not match");

return;

}

if(!terms){

e.preventDefault();

alert("Accept Terms First");

return;

}

});

}
/* =====================
MULTI STEP PLANNER
===================== */

const steps =
document.querySelectorAll(".step");

let currentStep = 0;

function showStep(index){

steps.forEach(step=>{
step.classList.remove("active");
});

steps[index].classList.add("active");

}

showStep(currentStep);

const nextBtn =
document.getElementById("nextBtn");

const prevBtn =
document.getElementById("prevBtn");

if(nextBtn){

nextBtn.addEventListener("click",()=>{

if(currentStep < steps.length-1){

currentStep++;

showStep(currentStep);

}

});

}

if(prevBtn){

prevBtn.addEventListener("click",()=>{

if(currentStep > 0){

currentStep--;

showStep(currentStep);

}

});

}

/* =====================
CARD SELECTION
===================== */

document
.querySelectorAll(".option-card")
.forEach(card=>{

card.addEventListener("click",()=>{

if(card.parentElement.classList.contains("multi")){

card.classList.toggle("selected");

}else{

card.parentElement
.querySelectorAll(".option-card")
.forEach(c=>c.classList.remove("selected"));

card.classList.add("selected");

}

});

});

/* =====================
GENERATE BUTTON
===================== */

const generateBtn =
document.getElementById("generateBtn");

if(generateBtn){

generateBtn.addEventListener("click",()=>{

generateBtn.innerHTML=
'<span class="spinner-border spinner-border-sm me-2"></span>Generating Journey...';

setTimeout(()=>{

window.location.href=
"trip-result.html";

},2000);

});

}
/* ==========================
SEARCH TRIPS
========================== */

const searchInput =
document.getElementById("tripSearch");

if(searchInput){

searchInput.addEventListener("keyup",()=>{

const search =
searchInput.value.toLowerCase();

document
.querySelectorAll(".trip-item")
.forEach(card=>{

const text =
card.innerText.toLowerCase();

card.parentElement.style.display =
text.includes(search)
? "block"
: "none";

});

});

}

/* ==========================
DELETE TRIP
========================== */

document
.querySelectorAll(".btn-danger")
.forEach(btn=>{

btn.addEventListener("click",()=>{

if(confirm("Delete this trip?")){

btn.closest(".col-md-4").remove();

}

});

});

/* ==========================
SAVE / SHARE BUTTONS
========================== */

document
.querySelectorAll(".btn-outline-light")
.forEach(btn=>{

btn.addEventListener("click",()=>{

alert(
btn.innerText +
" feature coming soon."
);

});

});

/* ==========================
EXPORT PDF MOCK
========================== */

document
.querySelectorAll(".btn-gold")
.forEach(btn=>{

if(btn.innerText.includes("Export")){

btn.addEventListener("click",()=>{

btn.innerHTML =
"Preparing PDF...";

setTimeout(()=>{

btn.innerHTML =
"Export PDF";

alert(
"PDF export will connect to backend later."
);

},1500);

});

}

});

const toggle =
document.getElementById(
"themeToggle"
);

toggle.addEventListener(
"click",
()=>{

document.body
.classList.toggle(
"light-mode"
);

});