const menu = document.querySelector(".user-menu");

if (menu) {
    const avatar = menu.querySelector(".avatar");

    avatar.addEventListener("click", function () {
        menu.classList,toggle("Open");
    });

    document.addEventListener("click", function (event) {
        if (!menu.contains(event.target)) {
            menu.classList.remove("Open");
        }

    });
}