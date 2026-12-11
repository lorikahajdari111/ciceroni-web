// Built-in data used only if the backend API can't be reached (e.g. server
// not running yet, or no landmarks added in the admin dashboard).
const FALLBACK_LANDMARKS = [
	{
		id: 'city-theater',
		name: 'Teatri i Qytetit të Gjilanit',
		category: 'Kulturë',
		description: 'Vendi kulturor për shfaqje skenike, koncerte dhe ngjarje komunitare në qendër të Gjilanit.',
		purpose: 'Shfaqje publike, produksione teatrale dhe programe kulturore qytetare.',
		history: 'Përfaqëson një nga pikat kryesore të takimit kulturor në Gjilan dhe mbështet jetën artistike vendore.',
		year: 'Disponueshme sipas kërkesës nga institucioni lokal',
		importance: 'Pikë kyçe kulturore për qytetin',
		location: 'Qendra e qytetit të Gjilanit, Kosovë',
		hours: 'Kontrollo orarin lokal ose listat e evenimenteve',
		search: 'Teatri i Qytetit të Gjilanit, Gjilan, Kosovë',
		keywords: ['teatër', 'skenë', 'koncert', 'performancë', 'auditorium', 'artist', 'shfaqje'],
		descriptionShort: 'Vendi kulturor për shfaqje dhe ngjarje.'
	},
	{
		id: 'public-library',
		name: 'Biblioteka Publike e Gjilanit',
		category: 'Arsim',
		description: 'Biblioteka kryesore publike ku banorët mund të lexojnë, studiojnë, marrin libra me huazim dhe marrin pjesë në aktivitete mësimore.',
		purpose: 'Leximi, kërkimi, studimi dhe arsimi publik.',
		history: 'Një institucion arsimor i gjatë që mbështet leximin dhe qasjen në njohuri në Gjilan.',
		year: 'E dhëna e institucioneve vendore e nevojshme',
		importance: 'Qendër arsimore dhe informative',
		location: 'Qendra e qytetit të Gjilanit, Kosovë',
		hours: 'Zakonisht gjatë javës; konfirmo me burimin lokal',
		search: 'Biblioteka Publike e Gjilanit, Gjilan, Kosovë',
		keywords: ['bibliotekë', 'libër', 'lexim', 'arkivë', 'studi', 'mësim', 'njohuri'],
		descriptionShort: 'Qendër publike e dijes dhe studimit.'
	},
	{
		id: 'police-station',
		name: 'Stacioni i Policisë së Gjilanit',
		category: 'Shërbim Publik',
		description: 'Njësia lokale e zbatimit të ligjit që ofron siguri publike, administrim dhe mbështetje për shërbime emergjente.',
		purpose: 'Shërbimet policore, siguria dhe mbështetja për qytetarët.',
		history: 'Pjesë e rrjetit të sigurisë publike komunal në Gjilan.',
		year: 'Të dhëna zyrtare të nevojshme',
		importance: 'Thelbësore për sigurinë dhe rendin qytetar',
		location: 'Gjilan, Kosovë',
		hours: 'Shërbim emergjent 24/7; oraret e zyrës ndryshojnë',
		search: 'Stacioni i Policisë së Gjilanit, Gjilan, Kosovë',
		keywords: ['polici', 'stacion', 'siguri', 'zyrë', 'autoritet', 'shenjë', 'makinë'],
		descriptionShort: 'Ndërtesë e sigurisë dhe rendit publik.'
	},
	{
		id: 'hospital',
		name: 'Spitali i Gjilanit / Qendra e Ambulancës',
		category: 'Kujdes Shëndetësor',
		description: 'Institucioni mjekësor që shërben qytetin me kujdes emergjent, shërbime për pacientët dhe mbështetje ambulancash.',
		purpose: 'Kujdes shëndetësor, trajtim emergjent dhe reagim i shpejtë.',
		history: 'Një institucion kyç shëndetësor për qytetarët e Gjilanit dhe zonave përreth.',
		year: 'Të dhëna zyrtare të nevojshme',
		importance: 'Qendër kritike e kujdesit shëndetësor dhe emergjencës',
		location: 'Gjilan, Kosovë',
		hours: 'Shërbim emergjent 24/7',
		search: 'Spitali i Gjilanit, Gjilan, Kosovë',
		keywords: ['spital', 'ambulancë', 'klinike', 'mjek', 'infermiere', 'emergjencë'],
		descriptionShort: 'Qendër e kujdesit shëndetësor dhe reagimit emergjent.'
	},
	{
		id: 'bus-station',
		name: 'Stacioni i Autobusëve të Gjilanit',
		category: 'Transport',
		description: 'Hub-i i transportit që lidh Gjilanin me qytete të tjera përmes linjave të autobusëve dhe udhëtimeve ndërqytetëse.',
		purpose: 'Transporti i pasagjerëve dhe lidhjet e udhëtimeve.',
		history: 'Pika e përditshme e transitit për punonjësit, studentët dhe udhëtarët në Gjilan.',
		year: 'Të dhëna zyrtare të nevojshme',
		importance: 'Porta kryesore e transportit publik',
		location: 'Gjilan, Kosovë',
		hours: 'Hapet sipas orareve të transportit',
		search: 'Stacioni i Autobusëve të Gjilanit, Gjilan, Kosovë',
		keywords: ['autobus', 'stacion', 'terminal', 'transport', 'udhëtim', 'linjë', 'platformë'],
		descriptionShort: 'Pika kryesore e lidhjes së autobusëve dhe transportit.'
	},
	{
		id: 'cafe-district',
		name: 'Zona e Kafeneve të Gjilanit',
		category: 'Mikpritje',
		description: 'Një koleksion kafene dhe bare ku vizitorët dhe banorët socializojnë, punojnë dhe relaksohen.',
		purpose: 'Kafe, takime shoqërore dhe mbledhje informale.',
		history: 'Kafenetë janë pjesë e rëndësishme e stilit të jetesës së qytetit dhe skenës lokale shoqërore.',
		year: 'Jeta urbane në zhvillim',
		importance: 'Hapësira popullore shoqërore dhe e takimeve',
		location: 'Qendra e qytetit të Gjilanit, Kosovë',
		hours: 'Zakonisht nga mëngjesi deri në mbrëmje vonë',
		search: 'Kafenetë në Gjilan, Gjilan, Kosovë',
		keywords: ['kafene', 'kafe', 'espresso', 'filxhan', 'bar', 'restorant', 'tryezë'],
		descriptionShort: 'Vende për kafe dhe takime sociale.'
	},
	{
		id: 'restaurant-zone',
		name: 'Zona e Restoranteve të Gjilanit',
		category: 'Mikpritje',
		description: 'Restorante dhe bare ushqimi që ofrojnë kuzhinë lokale dhe ndërkombëtare në qytet.',
		purpose: 'Ushqim, turizëm dhe mikpritje.',
		history: 'Përfaqëson kulturën e ushqimit dhe mikpritjes në rritje të qytetit.',
		year: 'Jeta urbane në zhvillim',
		importance: 'Destinacion ushqimor dhe mikpritës',
		location: 'Qendra e qytetit të Gjilanit, Kosovë',
		hours: 'Zakonisht nga drekë deri vonë në mbrëmje',
		search: 'Restorantet në Gjilan, Gjilan, Kosovë',
		keywords: ['restorant', 'ushqim', 'drekë', 'menu', 'shef', 'kuzhinë'],
		descriptionShort: 'Vende për darkë dhe ushqim.'
	},
	{
		id: 'art-monument',
		name: 'Monumenti Artistik',
		category: 'Trashëgimi',
		description: 'Një monument publik ose skulpturë që pasqyron identitetin artistik dhe memorien e qytetit.',
		purpose: 'Art publik, memorje dhe identitet kulturor.',
		history: 'Monumentet në Gjilan shpesh nderojnë njerëzit, ngjarjet ose temat lokale kulturore.',
		year: 'Varet nga monumenti i veçantë',
		importance: 'Simbol i memorjes lokale dhe artit',
		location: 'Gjilan, Kosovë',
		hours: 'Hapësirë e hapur, e aksesueshme në çdo kohë',
		search: 'Monumenti në Gjilan, Gjilan, Kosovë',
		keywords: ['monument', 'statujë', 'skulpturë', 'memorial', 'art', 'trashëgimi'],
		descriptionShort: 'Art publik dhe memorje kulturore.'
	},
	{
		id: 'city-park',
		name: 'Parku i Qytetit të Gjilanit',
		category: 'Rekreacion',
		description: 'Hapësirë e gjelbërt publike për ecje, pushim, aktivitete familjare dhe relaksim jashtë.',
		purpose: 'Rekreacion, relaksim dhe mbledhje shoqërore.',
		history: 'Parket e qytetit luajnë një rol të rëndësishëm në cilësinë e jetës urbane dhe mirëqenien komunitare.',
		year: 'Hapësirë publike e hapur',
		importance: 'Hapësirë e gjelbërt për qytetarët',
		location: 'Gjilan, Kosovë',
		hours: 'Hapësirë e hapur, e aksesueshme në çdo kohë',
		search: 'Park në Gjilan, Gjilan, Kosovë',
		keywords: ['park', 'kopshte', 'pemë', 'shkallë', 'barë', 'lojë', 'gjelbërim'],
		descriptionShort: 'Hapësirë publike e gjelbërt dhe rekreative.'
	},
	{
		id: 'historical-building',
		name: 'Ndërtesa Historike',
		category: 'Trashëgimi',
		description: 'Një ndërtesë e ruajtur që pasqyron zhvillimin arkitektonik dhe historik të Gjilanit.',
		purpose: 'Ruajtja e trashëgimisë dhe memorja publike.',
		history: 'Ndërtesat historike janë pjesë e historisë urbane dhe identitetit arkitektonik të qytetit.',
		year: 'Varet nga ndërtesa',
		importance: 'Ruajtja e historisë lokale dhe arkitekturës',
		location: 'Gjilan, Kosovë',
		hours: 'Varet nga vendi',
		search: 'Ndërtesa historike në Gjilan, Gjilan, Kosovë',
		keywords: ['ndërtesë', 'arkitekturë', 'muze', 'kullë', 'e vjetër', 'historic', 'trashëgimi'],
		descriptionShort: 'Arkitekturë historike dhe vend trashëgimie.'
	},
	{
		id: 'tourist-attraction',
		name: 'Atraksion Turistik',
		category: 'Turizëm',
		description: 'Një vend interesant për vizitorët që i shton vlerë hartës turistike të Gjilanit.',
		purpose: 'Interes vizitorësh, turizëm lokal dhe promovim i qytetit.',
		history: 'Gjilani ka një set në rritje atraksionesh që mbështesin zbulimin lokal dhe turizmin.',
		year: 'Varet nga atraksioni',
		importance: 'I rëndësishëm për turizëm dhe identitetin qytetar',
		location: 'Gjilan, Kosovë',
		hours: 'Varet nga vendi',
		search: 'Atraksion turistik në Gjilan, Gjilan, Kosovë',
		keywords: ['turist', 'atraksion', 'monument', 'shesh', 'pamje', 'plazh', 'destinacion'],
		descriptionShort: 'Vend interesant për vizitorë.'
	}
];

// The live list used everywhere else in this file. It starts as the fallback
// data and is replaced with data from the Django backend once loadLandmarks()
// finishes, so landmarks added/edited in the admin dashboard show up here.
let GJILAN_LANDMARKS = FALLBACK_LANDMARKS;
let landmarkMap = new Map(GJILAN_LANDMARKS.map((landmark) => [landmark.id, landmark]));
const DIRECTIONS_PAGE = '/directions/';
const MATCH_THRESHOLD = 0.55;

// MIN_SIMILARITY is an ABSOLUTE cosine-similarity floor (0 to 1) checked
// against the WINNING landmark's own reference photos specifically (see
// bestSimilarityForLabel below) -- not against the whole database. This
// catches the case where the KNN vote still "picks" a landmark even though
// none of that landmark's own photos actually look like the query.
// Tuning: open the browser console (F12) while testing. Every scan prints a
// line like "vote score: 0.67, similarity to winner's own photos: 0.38".
// - If a REAL landmark photo gets wrongly rejected, LOWER this (e.g. 0.35).
// - If an UNRELATED photo (laptop, random object) still gets matched,
//   look at what similarity value it got and RAISE this just above it
//   (e.g. 0.5-0.6). There is no universally correct number -- it depends on
//   your actual reference photos, so calibrate using the console numbers.
const MIN_SIMILARITY = 0.5;
const LANDMARKS_API_URL = '/api/landmarks/';

function normalizeLandmark(item) {
	return {
		...item,
		keywords: Array.isArray(item.keywords)
			? item.keywords
			: String(item.keywords || '').split(',').map((word) => word.trim()).filter(Boolean),
	};
}

let usingFallbackData = false;

async function loadLandmarks() {
	try {
		const response = await fetch(LANDMARKS_API_URL);
		if (!response.ok) throw new Error(`Request failed with ${response.status}`);
		const data = await response.json();
		if (Array.isArray(data) && data.length) {
			GJILAN_LANDMARKS = data.map(normalizeLandmark);
			usingFallbackData = false;
		} else {
			// Backend reachable but no landmarks saved yet -- not a fallback,
			// just an empty dashboard.
			GJILAN_LANDMARKS = [];
			usingFallbackData = false;
		}
	} catch (error) {
		console.warn('Could not load landmarks from the backend, using built-in placeholder list instead.', error);
		usingFallbackData = true;
	}
	landmarkMap = new Map(GJILAN_LANDMARKS.map((landmark) => [landmark.id, landmark]));
}

const els = {};
let mobilenetModel = null;
let knnClassifier = null;
let trainedLandmarkCount = 0;
let currentSource = null;
let lastRecognized = null;
let cameraStream = null;

function byId(id) {
	return document.getElementById(id);
}

function normalize(text) {
	return text.toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim();
}

function mapQueryUrl(query) {
	return `https://www.google.com/maps?q=${encodeURIComponent(query)}&output=embed`;
}

function routeUrl(query) {
	return `https://www.google.com/maps/dir/?api=1&destination=${encodeURIComponent(query)}`;
}

function setStatus(text, mode = 'muted') {
	els.modelStatus.textContent = text;
	els.modelStatus.className = `capture-status ${mode}`;
}

function setConfidence(text, mode = 'muted') {
	els.confidenceLabel.textContent = text;
	els.confidenceLabel.className = `capture-status ${mode}`;
}

function setNoResult(message) {
	els.resultSummary.innerHTML = `<p>${message}</p>`;
	els.suggestions.innerHTML = '';
	els.directionsLink.classList.add('disabled');
	if (els.detailPageLink) {
		els.detailPageLink.classList.add('disabled');
		els.detailPageLink.href = '#';
	}
	els.detailCategory.textContent = '-';
	els.detailLocation.textContent = '-';
	els.detailYear.textContent = '-';
	els.detailHours.textContent = '-';
	els.detailImportance.textContent = '-';
	els.detailDescription.textContent = '-';
	els.detailPurpose.textContent = '-';
	els.detailHistory.textContent = '-';
	lastRecognized = null;
}

function renderLandmarkDetails(landmark, confidenceLabel = 'Përputhje') {
	lastRecognized = landmark;
	els.resultSummary.innerHTML = `
		<h4>${landmark.name}</h4>
		<p>${landmark.descriptionShort}</p>
	`;
	els.detailName.textContent = landmark.name;
	els.detailCategory.textContent = landmark.category;
	els.detailLocation.textContent = landmark.location;
	els.detailYear.textContent = landmark.year;
	els.detailHours.textContent = landmark.hours;
	els.detailImportance.textContent = landmark.importance;
	els.detailDescription.textContent = landmark.description;
	els.detailPurpose.textContent = landmark.purpose;
	els.detailHistory.textContent = landmark.history;
	els.confidenceLabel.textContent = confidenceLabel;
	els.confidenceLabel.className = `capture-status ${confidenceLabel === 'Besim i lartë' ? 'accent' : 'muted'}`;
	els.directionsLink.href = `/directions/?landmark=${encodeURIComponent(landmark.id)}`;
	els.directionsLink.classList.remove('disabled');
	if (els.detailPageLink) {
		const detailSlug = landmark.slug || landmark.id;
	els.detailPageLink.href = `/objekti/${encodeURIComponent(detailSlug)}/`;
		els.detailPageLink.classList.remove('disabled');
	}
	els.suggestions.innerHTML = '';
}

function loadImageElement(url) {
	return new Promise((resolve, reject) => {
		const img = new Image();
		img.crossOrigin = 'anonymous';
		img.onload = () => resolve(img);
		img.onerror = () => reject(new Error(`Could not load image: ${url}`));
		img.src = url;
	});
}

// Teaches the KNN classifier what each landmark actually looks like, using
// EVERY reference photo available for it: the cover photo (landmark.photo)
// PLUS every extra angle/distance photo added to its gallery in the admin
// dashboard (landmark.gallery, backed by the PlaceImage model). Training on
// several photos per place — different angles, distances, times of day —
// is what lets the KNN classifier tell landmarks apart reliably. Landmarks
// without any photo yet simply can't be recognized until one is added.
let trainedImageCount = 0;

async function trainClassifierFromLandmarks() {
	knnClassifier = window.knnClassifier.create();
	trainedLandmarkCount = 0;
	trainedImageCount = 0;

	for (const landmark of GJILAN_LANDMARKS) {
		const gallery = Array.isArray(landmark.gallery) ? landmark.gallery : [];
		const photoUrls = [landmark.photo, ...gallery].filter(Boolean);
		if (!photoUrls.length) continue;

		let trainedForThisLandmark = 0;
		for (const url of photoUrls) {
			try {
				const img = await loadImageElement(url);
				const embedding = mobilenetModel.infer(img, true);
				knnClassifier.addExample(embedding, landmark.id);
				embedding.dispose();
				trainedForThisLandmark += 1;
				trainedImageCount += 1;
			} catch (error) {
				console.warn(`Could not train on a photo for "${landmark.name}".`, error);
			}
		}

		if (trainedForThisLandmark > 0) {
			trainedLandmarkCount += 1;
		}
	}
}

async function buildRecognitionModel() {
	if (!window.mobilenet || !window.knnClassifier) {
		throw new Error('Recognition libraries unavailable');
	}
	mobilenetModel = await mobilenet.load();
	await trainClassifierFromLandmarks();
}

function renderSuggestions(items) {
	if (!items.length) {
		els.suggestions.innerHTML = '';
		return;
	}

	els.suggestions.innerHTML = items.map((item) => `
		<div class="suggestion-card">
			<div>
				<strong>${item.name}</strong>
				<p>${item.category} · ${item.descriptionShort}</p>
			</div>
			<button type="button" data-landmark="${item.id}">Zgjidh</button>
		</div>
	`).join('');

	els.suggestions.querySelectorAll('button[data-landmark]').forEach((button) => {
		button.addEventListener('click', () => {
			const landmark = landmarkMap.get(button.dataset.landmark);
			if (landmark) {
				renderLandmarkDetails(landmark, 'Përputhje manuale');
			}
		});
	});
}

function buildLibraryCard(landmark) {
	return `
		<article class="library-card">
			<div>
				<p class="panel-kicker">${landmark.category}</p>
				<h4>${landmark.name}</h4>
			</div>
			<p>${landmark.descriptionShort}</p>
			<div class="card-actions">
				<button type="button" data-select-landmark="${landmark.id}">Shiko detajet</button>
				<a class="secondary-action" href="/directions/?landmark=${encodeURIComponent(landmark.id)}">Udhëzime</a>
			</div>
		</article>
	`;
}

function buildDirectionsCard(landmark) {
	return `
		<div class="col-lg-4 col-sm-6 col-xs-12">
			<div class="directions-quick-card" data-directions-landmark="${landmark.id}" onclick="this.querySelector('button').click()" style="cursor:pointer;">
				<p class="qc-cat">${landmark.category}</p>
				<h5>${landmark.name}</h5>
				<p>${landmark.location}</p>
				<button type="button" data-directions-landmark="${landmark.id}" style="display:none;">Shfaq</button>
			</div>
		</div>
	`;
}

function wireLibraryButtons(container, handler) {
	container.querySelectorAll('button').forEach((button) => {
		button.addEventListener('click', () => handler(button.dataset.selectLandmark || button.dataset.directionsLandmark));
	});
}

async function startCamera() {
	try {
		cameraStream = await navigator.mediaDevices.getUserMedia({
			video: { facingMode: 'environment' },
			audio: false
		});
		els.video.srcObject = cameraStream;
		els.video.hidden = false;
		els.preview.hidden = true;
		currentSource = 'camera';
		setStatus('Kamera e gati', 'accent');
	} catch (error) {
		setStatus('Leja e kamerës është bllokuar. Përdor ngarkimin në vend.', 'muted');
	}
}

function capturePhoto() {
	if (!els.video.srcObject) {
		setStatus('Nis kamerën së pari ose ngarko një imazh.', 'muted');
		return;
	}
	const width = els.canvas.width = els.video.videoWidth || 1280;
	const height = els.canvas.height = els.video.videoHeight || 720;
	const context = els.canvas.getContext('2d');
	context.drawImage(els.video, 0, 0, width, height);
	els.preview.src = els.canvas.toDataURL('image/jpeg', 0.92);
	els.preview.hidden = false;
	els.video.hidden = true;
	currentSource = els.preview;
	setStatus('Foto u kap', 'accent');
}

function loadFile(file) {
	if (!file) return;
	const reader = new FileReader();
	reader.onload = () => {
		els.preview.src = reader.result;
		els.preview.hidden = false;
		els.video.hidden = true;
		currentSource = els.preview;
		setStatus('Imazh i ngarkuar', 'accent');
	};
	reader.readAsDataURL(file);
}

// Returns the highest cosine similarity (0 to 1) between the query embedding
// and the reference photos stored for ONE SPECIFIC landmark (the one the KNN
// vote just picked as the winner). This is what MIN_SIMILARITY is checked
// against: it answers "does the photo we picked as the answer actually look
// like the winning landmark's own reference photos?" -- checking against
// the whole database (any landmark) would be wrong, because the KNN vote
// could pick landmark A while a photo belonging to landmark B happens to be
// the closest thing in the entire dataset; that tells us nothing about
// whether A is really a good match.
function bestSimilarityForLabel(embedding, label) {
	const dataset = knnClassifier.getClassifierDataset();
	const examples = dataset[label];
	if (!examples || examples.shape[0] === 0) return 0;
	return tf.tidy(() => {
		const queryVector = embedding.reshape([-1, 1]);
		const queryNorm = queryVector.div(queryVector.norm().add(1e-6));
		const exampleNorms = examples.norm('euclidean', 1, true).add(1e-6);
		const examplesNormalized = examples.div(exampleNorms);
		const similarities = examplesNormalized.matMul(queryNorm);
		return similarities.max().arraySync();
	});
}

async function recognizeObject() {
	if (!currentSource) {
		setNoResult('Kap ose ngarko një foto së pari.');
		return;
	}

	if (!mobilenetModel || !knnClassifier) {
		setStatus('Modeli i njohjes po ngarkohet ende.', 'muted');
		return;
	}

	if (trainedLandmarkCount === 0) {
		setNoResult('Nuk ka asnjë objekt me foto referencë ende. Shto një për secilin vend në panelin e administratorit që aplikacioni të mësojë se si duket.');
		renderSuggestions([]);
		setConfidence('Jo trajnuar', 'muted');
		return;
	}

	if (trainedLandmarkCount === 1) {
		setNoResult('Vetëm një vendndodhje ka një foto referencë, kështu që aplikacioni nuk mund të dallojë vendndodhjet akoma. Shto një foto për të paktën një tjetër në panelin e administratorit.');
		renderSuggestions([]);
		setConfidence('Të dhëna të pamjaftueshme', 'muted');
		return;
	}

	setStatus('Analizon foton...', 'accent');
	try {
		const embedding = mobilenetModel.infer(currentSource, true);
		const k = Math.min(3, trainedLandmarkCount);
		const result = await knnClassifier.predictClass(embedding, k);
		const similarity = bestSimilarityForLabel(embedding, result.label);
		embedding.dispose();

		const landmark = landmarkMap.get(result.label);
		const score = result.confidences[result.label] || 0;
		const ranked = Object.entries(result.confidences)
			.filter(([id]) => id !== result.label)
			.sort((a, b) => b[1] - a[1])
			.map(([id]) => landmarkMap.get(id))
			.filter(Boolean);

		console.debug(`Recognition check -> winner: ${landmark ? landmark.name : result.label}, vote score: ${score.toFixed(2)}, similarity to winner's own photos: ${similarity.toFixed(2)}`);

		if (landmark && score >= MATCH_THRESHOLD && similarity >= MIN_SIMILARITY) {
			const isHighConfidence = score >= MATCH_THRESHOLD + 0.35 && similarity >= MIN_SIMILARITY + 0.2;
			renderLandmarkDetails(landmark, isHighConfidence ? 'Besim i lartë' : 'Përputhje');
			renderSuggestions([]);
			setConfidence(`${isHighConfidence ? 'Besim i lartë' : 'Përputhje'} (${Math.round(score * 100)}%)`, isHighConfidence ? 'accent' : 'muted');
			return;
		}

		if (similarity < MIN_SIMILARITY) {
			setNoResult('Ky objekt nuk u gjet. Provo një foto tjetër, ose ky objekt mund të mos jetë shtuar ende në sistem.');
		} else {
			setNoResult('Aplikacioni nuk mund ta përputhte me siguri këtë foto me një vendndodhje të Gjilanit. Provo një foto më të qartë dhe më të afërt të ndërtesës, ose zgjidh nga lista e vendndodhjeve.');
		}
		renderSuggestions([]);
		setConfidence(`Besim i ulët (${Math.round(score * 100)}%)`, 'muted');
	} catch (error) {
		console.error(error);
		setNoResult('Njohja dështoi. Faqet e kamerës dhe të hartës vazhdojnë të funkcionalizohen, dhe mund të zgjidhni një vendndodhje manualisht më poshtë.');
		renderSuggestions([]);
		setConfidence('Mode rezervë', 'muted');
	}
}

function clearPhoto() {
	els.preview.removeAttribute('src');
	els.preview.hidden = true;
	els.video.hidden = false;
	currentSource = null;
	setStatus('Gati', 'muted');
	setConfidence('Duke pritur', 'muted');
	setNoResult('Bëj një foto ose ngarko një imazh për të filluar.');
}

function setLandmarkFromId(id, page = 'home') {
	const landmark = landmarkMap.get(id);
	if (!landmark) return;
	if (page === 'home') {
		renderLandmarkDetails(landmark, 'Përputhje manuale');
		const card = document.getElementById('capture-panel');
		if (card) card.scrollIntoView({ behavior: 'smooth', block: 'start' });
	} else {
		updateDirectionsView(landmark);
	}
}

function updateDirectionsView(landmark) {
	if (!landmark) return;
	elsDir.name.textContent = landmark.name;
	elsDir.category.textContent = landmark.category;
	elsDir.location.textContent = landmark.location;
	elsDir.hours.textContent = landmark.hours;
	elsDir.importance.textContent = landmark.importance;
	elsDir.description.textContent = landmark.description;
	elsDir.purpose.textContent = landmark.purpose;
	elsDir.history.textContent = landmark.history;
	elsDir.desc.textContent = `${landmark.name} është shënuar në hartë më poshtë.`;
	elsDir.select.value = landmark.id;
	elsDir.mapFrame.src = mapQueryUrl(landmark.search);
	elsDir.routeLink.href = routeUrl(landmark.search);
	elsDir.openMapsLink.href = `https://www.google.com/maps/search/?api=1&query=${encodeURIComponent(landmark.search)}`;
	elsDir.library.innerHTML = GJILAN_LANDMARKS.slice(0, 6).map(buildDirectionsCard).join('');
	wireLibraryButtons(elsDir.library, (id) => updateDirectionsView(landmarkMap.get(id)));
}

const elsDir = {};

function initHome() {
	if (els.landmarkCount) {
		els.landmarkCount.textContent = GJILAN_LANDMARKS.length;
	}
	setNoResult('Bëj një foto ose ngarko një imazh për të filluar.');

	byId('start-camera').addEventListener('click', startCamera);
	byId('capture-photo').addEventListener('click', capturePhoto);
	byId('recognize-object').addEventListener('click', recognizeObject);
	byId('clear-photo').addEventListener('click', clearPhoto);
	byId('upload-photo').addEventListener('change', (event) => loadFile(event.target.files && event.target.files[0]));
}

function initDirections() {
	const params = new URLSearchParams(window.location.search);
	const initialId = params.get('landmark') || GJILAN_LANDMARKS[0].id;
	elsDir.select.innerHTML = GJILAN_LANDMARKS.map((landmark) => `<option value="${landmark.id}">${landmark.name}</option>`).join('');
	elsDir.library.innerHTML = GJILAN_LANDMARKS.slice(0, 6).map(buildDirectionsCard).join('');
	wireLibraryButtons(elsDir.library, (id) => updateDirectionsView(landmarkMap.get(id)));
	updateDirectionsView(landmarkMap.get(initialId));
	elsDir.select.addEventListener('change', () => updateDirectionsView(landmarkMap.get(elsDir.select.value)));
	elsDir.loadButton.addEventListener('click', () => updateDirectionsView(landmarkMap.get(elsDir.select.value)));
}

async function initModel() {
	try {
		await buildRecognitionModel();
		if (usingFallbackData) {
			setStatus('Nuk mund të arrihet shërbimi, kështu që po shfaqen të dhëna të paracaktuara, JO përmbajtja reale e panelit. Kontrollo që serveri Django të jetë në punë dhe të jetë migruar, pastaj rifresko këtë faqe.', 'muted');
		} else if (trainedLandmarkCount >= 2) {
			setStatus('Modeli i njohjes u ngarkua', 'accent');
		} else if (trainedLandmarkCount === 1) {
			setStatus('Vetëm 1 vendndodhje ka një foto referencë. Shto të paktën një tjetër në panelin e administratorit që aplikacioni të mund të dallojë vendndodhjet.', 'muted');
		} else {
			setStatus('Modeli i njohjes u ngarkua, por asnjë vendndodhje nuk ka ende foto. Shto foto në panelin e administratorit.', 'muted');
		}
	} catch (error) {
		console.error(error);
		setStatus('Modeli i njohjes nuk është në dispozicion. Zgjedhja manuale është aktivizuar.', 'muted');
	}
}

document.addEventListener('DOMContentLoaded', async () => {
	els.video = byId('camera-stream');
	els.preview = byId('capture-preview');
	els.canvas = byId('capture-canvas');
	els.modelStatus = byId('model-status');
	els.confidenceLabel = byId('confidence-label');
	els.resultSummary = byId('result-summary');
	els.detailName = byId('detail-name');
	els.detailCategory = byId('detail-category');
	els.detailLocation = byId('detail-location');
	els.detailYear = byId('detail-year');
	els.detailHours = byId('detail-hours');
	els.detailImportance = byId('detail-importance');
	els.detailDescription = byId('detail-description');
	els.detailPurpose = byId('detail-purpose');
	els.detailHistory = byId('detail-history');
	els.suggestions = byId('suggestions');
	els.directionsLink = byId('directions-link');
	els.detailPageLink = byId('detail-page-link');
	els.landmarkCount = byId('landmark-count');

	elsDir.name = byId('directions-name');
	elsDir.category = byId('dir-category');
	elsDir.location = byId('dir-location');
	elsDir.hours = byId('dir-hours');
	elsDir.importance = byId('dir-importance');
	elsDir.description = byId('dir-description');
	elsDir.purpose = byId('dir-purpose');
	elsDir.history = byId('dir-history');
	elsDir.desc = byId('directions-description');
	elsDir.select = byId('directions-landmark');
	elsDir.loadButton = byId('load-directions');
	elsDir.mapFrame = byId('map-frame');
	elsDir.routeLink = byId('route-link');
	elsDir.openMapsLink = byId('open-maps-link');
	elsDir.library = byId('directions-library');

	await loadLandmarks();

	if (document.getElementById('camera-stream')) {
		initHome();
		await initModel();
		return;
	}

	if (document.getElementById('directions-landmark')) {
		initDirections();
		return;
	}
});
