import * as THREE from 'three';

// CUMA AVATAR YANG DIGANTI - kantor & logic tetep
export function makeAvatarRoblox(opts: { skin?: string; shirt?: string; pants?: string; hair?: string; variant?: string; nameTag?: string } = {}) {
  const isIna = opts.variant === 'ina';
  const isBudi = opts.variant === 'budi';
  const isIan = opts.variant === 'ian';
  const isJojo = opts.variant === 'jojo';
  const isFaisal = opts.variant === 'faisal';
  const skin = opts.skin ?? '#ffcf9e';
  const shirt = opts.shirt ?? '#2dd4bf';
  const pants = opts.pants ?? '#1e40af';
  const hair = opts.hair ?? '#111111';
  const g = new THREE.Group();
  const mSkin = new THREE.MeshLambertMaterial({ color: skin });
  const mShirt = new THREE.MeshLambertMaterial({ color: shirt });
  const mPants = new THREE.MeshLambertMaterial({ color: pants });
  const mHair = new THREE.MeshLambertMaterial({ color: hair });
  const mDark = new THREE.MeshLambertMaterial({ color: '#111111' });
  const mWhite = new THREE.MeshLambertMaterial({ color: '#ffffff' });
  const mPink = new THREE.MeshLambertMaterial({ color: '#ff8a8a' });
  const mCyan = new THREE.MeshLambertMaterial({ color: '#00e5ff', emissive: '#00e5ff', emissiveIntensity: 0.6 });
  const mGrey = new THREE.MeshLambertMaterial({ color: '#334155' });
  const mBrownEye = new THREE.MeshLambertMaterial({ color: '#4a2c14' });
  const mBlazer = new THREE.MeshLambertMaterial({ color: '#1e3a8a' });
  const mLip = new THREE.MeshLambertMaterial({ color: '#e84393' });
  const mGlass = new THREE.MeshLambertMaterial({ color: '#111111' });
  const mSkirt = new THREE.MeshLambertMaterial({ color: '#2d3436' });
  const mHoodie = new THREE.MeshLambertMaterial({ color: '#00b894' });
  const mEarring = new THREE.MeshLambertMaterial({ color: '#fdcb6e' });
  const mBeard = new THREE.MeshLambertMaterial({ color: '#1a1a1a' });

  // KEPALA KOTAK
  const head = new THREE.Mesh(new THREE.BoxGeometry(0.38, 0.36, 0.36), mSkin);
  head.position.y = 1.62; g.add(head);

  // RAMBUT PENDEK RAPI - tetep
  const hairTop = new THREE.Mesh(new THREE.BoxGeometry(0.40, 0.07, 0.38), mHair);
  hairTop.position.y = 1.845; g.add(hairTop);
  const hairBack = new THREE.Mesh(new THREE.BoxGeometry(0.40, 0.16, 0.05), mHair);
  hairBack.position.set(0, 1.74, -0.19); g.add(hairBack);
  if (isIna) {
    const longL = new THREE.Mesh(new THREE.BoxGeometry(0.06, 0.50, 0.30), mHair);
    longL.position.set(-0.21, 1.55, 0); g.add(longL);
    const longR = longL.clone(); longR.position.x = 0.21; g.add(longR);
    const longBack = new THREE.Mesh(new THREE.BoxGeometry(0.40, 0.50, 0.06), mHair);
    longBack.position.set(0, 1.55, -0.21); g.add(longBack);
  }
  if (isFaisal) {
    const quiff = new THREE.Mesh(new THREE.BoxGeometry(0.30, 0.06, 0.16), mHair);
    quiff.position.set(0, 1.88, 0.10); g.add(quiff);
    const sideL = new THREE.Mesh(new THREE.BoxGeometry(0.04, 0.14, 0.30), mHair);
    sideL.position.set(-0.19, 1.74, 0); g.add(sideL);
    const sideR = sideL.clone(); sideR.position.x = 0.19; g.add(sideR);
  }

  // MUKA LENGKAP
  const browL = new THREE.Mesh(new THREE.BoxGeometry(0.08, 0.02, 0.02), mHair);
  browL.position.set(-0.09, 1.71, 0.2); g.add(browL);
  const browR = browL.clone(); browR.position.x = 0.09; g.add(browR);
  const eyeL = new THREE.Mesh(new THREE.BoxGeometry(isFaisal ? 0.09 : 0.07, isFaisal ? 0.10 : 0.08, 0.02), mWhite);
  eyeL.position.set(-0.09, 1.64, 0.2); g.add(eyeL);
  const eyeR = eyeL.clone(); eyeR.position.x = 0.09; g.add(eyeR);
  const pupilL = new THREE.Mesh(new THREE.BoxGeometry(isFaisal ? 0.05 : 0.035, isFaisal ? 0.07 : 0.05, 0.02), isFaisal ? mBrownEye : mDark);
  pupilL.position.set(-0.09, 1.64, 0.225); g.add(pupilL);
  if (isFaisal) {
    const hlL = new THREE.Mesh(new THREE.BoxGeometry(0.015, 0.015, 0.01), mWhite);
    hlL.position.set(-0.10, 1.66, 0.24); g.add(hlL);
    const hlR = hlL.clone(); hlR.position.x = 0.08; g.add(hlR);
  }
  if (isIan || isJojo) {
    const frameL = new THREE.Mesh(new THREE.BoxGeometry(0.11, 0.09, 0.01), mGlass);
    frameL.position.set(-0.09, 1.64, 0.245); g.add(frameL);
    const frameR = frameL.clone(); frameR.position.x = 0.09; g.add(frameR);
  }
  const pupilR = pupilL.clone(); pupilR.position.x = 0.09; g.add(pupilR);
  const nose = new THREE.Mesh(new THREE.BoxGeometry(0.04, 0.06, 0.03), new THREE.MeshLambertMaterial({ color: '#e8a87c' }));
  nose.position.set(0, 1.57, 0.215); g.add(nose);
  const cheekL = new THREE.Mesh(new THREE.BoxGeometry(0.05, 0.04, 0.01), mPink);
  cheekL.position.set(-0.15, 1.54, 0.2); g.add(cheekL);
  const cheekR = cheekL.clone(); cheekR.position.x = 0.15; g.add(cheekR);
  const mouth = new THREE.Mesh(new THREE.BoxGeometry(isFaisal ? 0.12 : isIna ? 0.08 : 0.10, 0.025, 0.02), isIna ? mLip : mDark);
  mouth.position.set(0, 1.50, 0.21); g.add(mouth);
  if (isBudi) {
    const mustache = new THREE.Mesh(new THREE.BoxGeometry(0.14, 0.03, 0.02), mBeard);
    mustache.position.set(0, 1.545, 0.215); g.add(mustache);
  }
  if (isJojo) {
    const goatee = new THREE.Mesh(new THREE.BoxGeometry(0.08, 0.04, 0.02), mBeard);
    goatee.position.set(0, 1.44, 0.215); g.add(goatee);
  }
  if (isFaisal) {
    const beard = new THREE.Mesh(new THREE.BoxGeometry(0.20, 0.05, 0.02), mBeard);
    beard.position.set(0, 1.445, 0.2); g.add(beard);
    const jawL = new THREE.Mesh(new THREE.BoxGeometry(0.03, 0.08, 0.02), mBeard);
    jawL.position.set(-0.165, 1.50, 0.2); g.add(jawL);
    const jawR = jawL.clone(); jawR.position.x = 0.16; g.add(jawR);
  }

  // CIRI AI AGENTRY - cuma tambahan di kepala & badan
  // 1. Headset AI - band + mic
  const band = new THREE.Mesh(new THREE.BoxGeometry(0.42, 0.05, 0.38), mGrey);
  band.position.y = 1.80; g.add(band);
  const mic = new THREE.Mesh(new THREE.BoxGeometry(0.02, 0.02, 0.16), mGrey);
  mic.position.set(0.19, 1.52, 0.14); g.add(mic);
  const micTip = new THREE.Mesh(new THREE.BoxGeometry(0.04, 0.04, 0.04), mCyan);
  micTip.position.set(0.19, 1.52, 0.22); g.add(micTip);
  // 2. Antena AI + lampu nyala
  const antenna = new THREE.Mesh(new THREE.BoxGeometry(0.02, 0.14, 0.02), mGrey);
  antenna.position.set(0.14, 1.94, 0); g.add(antenna);
  const lamp = new THREE.Mesh(new THREE.BoxGeometry(0.06, 0.06, 0.06), mCyan);
  lamp.position.set(0.14, 2.03, 0); g.add(lamp);
  // 3. Badge AI di dada
  const badge = new THREE.Mesh(new THREE.BoxGeometry(0.14, 0.08, 0.02), mCyan);
  badge.position.set(0, 1.18, 0.14); g.add(badge);

  // BADAN + TANGAN + KAKI - tetep Roblox kotak
  const body = new THREE.Mesh(new THREE.BoxGeometry(0.46, 0.55, 0.26), isFaisal ? mBlazer : mShirt);
  body.position.y = 1.08; g.add(body);
  if (isIna) {
    const skirt = new THREE.Mesh(new THREE.BoxGeometry(0.48, 0.28, 0.30), mSkirt);
    skirt.position.set(0, 0.72, 0); g.add(skirt);
  }
  if (isIan) {
    const pocket = new THREE.Mesh(new THREE.BoxGeometry(0.22, 0.14, 0.02), mHoodie);
    pocket.position.set(0, 0.95, 0.14); g.add(pocket);
  }
  if (isJojo) {
    const tie = new THREE.Mesh(new THREE.BoxGeometry(0.05, 0.30, 0.02), mDark);
    tie.position.set(0, 1.12, 0.14); g.add(tie);
  }
  if (isFaisal) {
    const tee = new THREE.Mesh(new THREE.BoxGeometry(0.16, 0.45, 0.02), mWhite);
    tee.position.set(0, 1.06, 0.14); g.add(tee);
    const lapelL = new THREE.Mesh(new THREE.BoxGeometry(0.07, 0.30, 0.02), mBlazer);
    lapelL.position.set(-0.11, 1.20, 0.14); lapelL.rotation.z = 0.3; g.add(lapelL);
    const lapelR = lapelL.clone(); lapelR.position.x = 0.11; lapelR.rotation.z = -0.3; g.add(lapelR);
  }
  const armL = new THREE.Group(); armL.position.set(-0.30, 1.32, 0);
  const armLMesh = new THREE.Mesh(new THREE.BoxGeometry(0.14, 0.50, 0.16), mShirt);
  armLMesh.position.y = -0.25; armL.add(armLMesh); g.add(armL);
  const armR = new THREE.Group(); armR.position.set(0.30, 1.32, 0);
  const armRMesh = new THREE.Mesh(new THREE.BoxGeometry(0.14, 0.50, 0.16), mShirt);
  armRMesh.position.y = -0.25; armR.add(armRMesh); g.add(armR);
  const legL = new THREE.Group(); legL.position.set(-0.12, 0.78, 0);
  const legLMesh = new THREE.Mesh(new THREE.BoxGeometry(0.18, 0.65, 0.20), mPants);
  legLMesh.position.y = -0.32; legL.add(legLMesh); g.add(legL);
  const legR = new THREE.Group(); legR.position.set(0.12, 0.78, 0);
  const legRMesh = new THREE.Mesh(new THREE.BoxGeometry(0.18, 0.65, 0.20), mPants);
  legRMesh.position.y = -0.32; legR.add(legRMesh); g.add(legR);

  return { group: g, head, body, armL, armR, legL, legR, hairTop };
}
export const ROBLOX_COLORS: Record<string, { shirt: string; pants: string; hair: string; skin: string }> = {
  faisal: { shirt: '#1e3a8a', pants: '#0f172a', hair: '#0a0a0a', skin: '#e8b88a' },
  ina: { shirt: '#e84393', pants: '#2d3436', hair: '#1a0f0a', skin: '#ffd9b3' },
  budi: { shirt: '#0984e3', pants: '#2d3436', hair: '#2d1a0e', skin: '#e8b88a' },
  ian: { shirt: '#00b894', pants: '#2d3436', hair: '#4a2c14', skin: '#fcd7b0' },
  jojo: { shirt: '#6c5ce7', pants: '#2d3436', hair: '#0a0a0a', skin: '#c98a5a' },
  alya: { shirt: '#ef4444', pants: '#2d3436', hair: '#1a0f0a', skin: '#ffd9b3' },
  sarah: { shirt: '#16a34a', pants: '#2d3436', hair: '#2d1a0e', skin: '#fcd7b0' },
  raka: { shirt: '#2563eb', pants: '#0f172a', hair: '#0a0a0a', skin: '#e8b88a' },
  dimas: { shirt: '#8b5cf6', pants: '#334155', hair: '#0a0a0a', skin: '#c98a5a' },
  default: { shirt: '#f97316', pants: '#334155', hair: '#78350f', skin: '#fcd7b0' },
};
