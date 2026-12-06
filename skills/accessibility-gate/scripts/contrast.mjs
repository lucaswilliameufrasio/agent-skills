#!/usr/bin/env node
// Compute a WCAG contrast ratio and propose the nearest shade that meets a target.
// Usage: node contrast.mjs <foreground> <background> [target=4.5]
const [fg, bg, targetArg] = process.argv.slice(2);
if (!fg || !bg) {
	console.error('usage: node contrast.mjs <foreground> <background> [target=4.5]');
	process.exit(2);
}
const target = Number(targetArg ?? 4.5);
const hex = (value) => {
	if (!/^#?[0-9a-f]{6}$/i.test(value ?? '')) throw new Error(`invalid color: ${value}`);
	const raw = value.replace('#', '');
	return [0, 2, 4].map((i) => parseInt(raw.slice(i, i + 2), 16));
};
const channel = (value) => {
	const c = value / 255;
	return c <= 0.04045 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4;
};
const luminance = (rgb) =>
	0.2126 * channel(rgb[0]) + 0.7152 * channel(rgb[1]) + 0.0722 * channel(rgb[2]);
const ratio = (a, b) => {
	const [light, dark] = [luminance(a), luminance(b)].sort((x, y) => y - x);
	return (light + 0.05) / (dark + 0.05);
};
const toHex = (rgb) =>
	'#' +
	rgb
		.map((v) => Math.round(v).toString(16).padStart(2, '0'))
		.join('');
const shade = (rgb, factor) => rgb.map((v) => Math.min(255, Math.max(0, v * factor)));

const foreground = hex(fg);
const background = hex(bg);
const current = ratio(foreground, background);
console.log(
	`ratio ${current.toFixed(2)}:1 (${toHex(foreground)} on ${toHex(background)}, target ${target})`
);

if (current >= target) {
	console.log('already meets the target; no change needed');
	process.exit(0);
}

for (const [label, direction] of [
	['darker', 'dark'],
	['lighter', 'light']
]) {
	let suggestion = null;
	for (let step = 1; step <= 100; step += 1) {
		const factor = direction === 'dark' ? 1 - step / 200 : 1 + step / 200;
		const candidate = shade(foreground, factor);
		if (toHex(candidate) === toHex(foreground)) continue;
		if (ratio(candidate, background) >= target) {
			suggestion = `${toHex(candidate)} (${ratio(candidate, background).toFixed(2)}:1)`;
			break;
		}
	}
	console.log(`${label}: ${suggestion ?? 'no shade reaches the target'}`);
}
