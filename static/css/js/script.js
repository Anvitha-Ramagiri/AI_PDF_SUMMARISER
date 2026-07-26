const form = document.getElementById("uploadForm");

if (form) {

    form.addEventListener("submit", function () {

        document.getElementById("loading").style.display = "flex";

    });

}