(() => {
	const today = new Date();
	if (today.getMonth() !== 3 || today.getDate() !== 1) return;

	const normalName = 'High School Computer Science Clubs Association';
	const aprilFoolsName = 'Hubbybucketpotato Super Cool Spectactular Awesome';
	document.title = document.title.replace(normalName, aprilFoolsName);
	for (const name of document.querySelectorAll('[data-hscsa-name]')) {
		name.textContent = aprilFoolsName;
	}
})();
