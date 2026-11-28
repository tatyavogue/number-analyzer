
const languageSwitcher = document.querySelector(".language-switcher");

let isSubmitting = false;

languageSwitcher.addEventListener("submit", function(event) {
    if (isSubmitting) {
        return;
    }

    event.preventDefault();

    const selectedLanguage = event.submitter.value;

    if (selectedLanguage === "ru") {
        languageSwitcher.classList.add("is-ru");
    } else {
        languageSwitcher.classList.remove("is-ru");
    }

    languageSwitcher.querySelectorAll("button").forEach(function(button) {
        button.classList.toggle("active", button.value === selectedLanguage);
    });

    const submitButton = event.submitter;

    setTimeout(function() {
        isSubmitting = true;
        languageSwitcher.requestSubmit(submitButton);
    }, 250);
});
