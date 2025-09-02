const sections = document.querySelectorAll(".tabs-block");

sections.forEach(function (section) {
	const saivoElement = section.querySelector(".investAtTabs_label");
	const btnList = section.querySelectorAll(".btn-list-anim");
	const contentTabs = section.querySelectorAll(".content-text");

	btnList.forEach(function (btn, index) {
		btn.addEventListener("click", function () {
			const distance = btn.offsetLeft;
			saivoElement.style.left = `${distance}px`;
			saivoElement.style.width = `${btn.offsetWidth}px`;

			const activeBtn = section.querySelector(".InvestAt_btnActive__hfpPr");
			if (activeBtn) {
				activeBtn.classList.remove("InvestAt_btnActive__hfpPr");
			}

			btn.classList.add("InvestAt_btnActive__hfpPr");

			// Показываем соответствующий контент
			contentTabs.forEach(function (contentTab, contentIndex) {
				if (index === contentIndex) {
					contentTab.classList.add("active-tab");
				} else {
					contentTab.classList.remove("active-tab");
				}
			});
		});
	});
});




function isElementInViewport(element) {
	var rect = element.getBoundingClientRect();
	return (
	  rect.top >= 0 &&
	  rect.left >= 0 &&
	  rect.bottom <= (window.innerHeight || document.documentElement.clientHeight) &&
	  rect.right <= (window.innerWidth || document.documentElement.clientWidth)
	);
  }
  
  var elements = document.querySelectorAll(".anim-respiration");
  
  function handleScroll() {
	elements.forEach(function (element) {
	  if (isElementInViewport(element)) {
		element.classList.add("animate");
	  }
	});
  
	// Удалите обработчик события после того, как все элементы станут видимыми
	if (document.querySelectorAll(".anim-respiration.animate").length === elements.length) {
	  window.removeEventListener("scroll", handleScroll);
	}
  }
  
  window.addEventListener("scroll", handleScroll);
  


  



  