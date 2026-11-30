import React from 'react';
import {AbsoluteFill, interpolate, spring, useCurrentFrame, useVideoConfig, Easing} from 'remotion';
// A logbook page fills in line by line while the camera drifts; a stamp lands at the end.
const lines = ['02:00  Corridor B checked', '02:30  Lights flicker, east wing', '03:00  Door 14 found open', '03:12  Door 14 closed. Nobody near.'];
export const Ledger: React.FC = () => {
  const f = useCurrentFrame(); const {fps, width, height} = useVideoConfig();
  const vertical = height > width;
  const cam = interpolate(f, [0, 150], [1, 1.12], {easing: Easing.inOut(Easing.sin)});
  const drift = interpolate(f, [0, 150], [0, vertical ? -40 : -80]);
  const stamp = spring({frame: f - 115, fps, config: {damping: 12, stiffness: 180}});
  return (
    <AbsoluteFill style={{background: '#14110d', alignItems: 'center', justifyContent: 'center'}}>
      <div style={{transform: `translateX(${drift}px) scale(${cam})`, width: vertical ? 900 : 1200, padding: 70,
        background: '#e9dfc6', borderRadius: 8, boxShadow: '0 40px 120px rgba(0,0,0,.6)', fontFamily: 'DejaVu Sans Mono, monospace'}}>
        <div style={{fontSize: vertical ? 44 : 48, color: '#5a1d14', marginBottom: 40, letterSpacing: 2}}>NIGHT LOG · TEST</div>
        {lines.map((l, i) => {
          const start = 10 + i * 24; const chars = Math.max(0, Math.floor((f - start) * 1.6));
          return <div key={i} style={{fontSize: vertical ? 36 : 40, color: '#2a241c', margin: '22px 0', minHeight: 50}}>{l.slice(0, chars)}</div>;
        })}
        <div style={{position: 'absolute', right: vertical ? 60 : 120, bottom: vertical ? 120 : 80, transform: `rotate(-12deg) scale(${2 - stamp})`,
          opacity: stamp, border: '6px solid #a3271b', color: '#a3271b', fontSize: 64, padding: '8px 24px', fontWeight: 700}}>UNRESOLVED</div>
      </div>
    </AbsoluteFill>
  );
};
