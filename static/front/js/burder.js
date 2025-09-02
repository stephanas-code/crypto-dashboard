document.addEventListener("DOMContentLoaded", function() {
    let buttonOpen = document.querySelector(".Header_headerRowRightBurger__keW1B");
    let burgerMenu = document.querySelector(".Header_headerRowCenterWrapper__DX-ZX");
  //   let body = document.querySelector("body");
  
    buttonOpen.addEventListener("click", function() {
      burgerMenu.classList.toggle("Header_active__iMxBb");
      buttonOpen.classList.toggle("Header_active__iMxBb");
    });
  
});
  





document.addEventListener("DOMContentLoaded", () => {
  const buttons = document.querySelectorAll(".Header_headerRowRightLocalization__ATyuu");
  const menus = document.querySelectorAll(".Header_headerRowRightLocalizationItems__7QDKx");
  const icons = document.querySelectorAll(".icon-language");

  buttons.forEach((button, index) => {
    button.addEventListener("click", () => {
      menus[index].classList.toggle("language-block-menu");
      icons[index].classList.toggle("language-block");
    });
  });
});
