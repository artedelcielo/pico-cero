"use client";

import React, { useEffect, useState } from 'react';

const icons = [
  // Aguacate sutil
  <svg key="avocado" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1" strokeLinecap="round" strokeLinejoin="round"><path d="M12 2c-3.1 0-5.8 2.6-6.8 5.6-1.5 4.5.3 9.4 4.3 12.4 1.5 1.1 3.5 1.1 5 0 4-3 5.8-7.9 4.3-12.4C17.8 4.6 15.1 2 12 2z"/><circle cx="12" cy="14" r="3"/></svg>,
  // Hoja / Kale
  <svg key="leaf" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1" strokeLinecap="round" strokeLinejoin="round"><path d="M11 20A7 7 0 0 1 9.8 6.1C15.5 5 17 4.48 19 2c1 2 2 3.5 2 8a7 7 0 0 1-7 7"/><path d="M16 14s-2-1-3-1-3 1-3 1"/><path d="M11 20A7 7 0 0 1 4 13c0-4.5 1-6 2-8 2 2.48 3.5 3 9.2 4.1A7 7 0 0 1 11 20z"/><path d="M7 13s2-1 3-1 3 1 3 1"/></svg>,
  // Arándano / Baya
  <svg key="berry" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1" strokeLinecap="round" strokeLinejoin="round"><circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="2"/><path d="M12 4v2"/><path d="M12 18v2"/><path d="M4 12h2"/><path d="M18 12h2"/></svg>,
  // Nuez / Semilla
  <svg key="nut" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1" strokeLinecap="round" strokeLinejoin="round"><path d="M12 2L4.5 9.5a5 5 0 0 0 0 7L12 22l7.5-5.5a5 5 0 0 0 0-7L12 2z"/></svg>
];

interface Particle {
  id: number;
  x: number;
  y: number;
  size: number;
  rotation: number;
  iconIndex: number;
  delay: number;
  duration: number;
}

export default function FoodBackground() {
  const [particles, setParticles] = useState<Particle[]>([]);

  useEffect(() => {
    const p: Particle[] = [];
    for (let i = 0; i < 15; i++) {
      p.push({
        id: i,
        x: Math.random() * 100,
        y: Math.random() * 100,
        size: Math.random() * 40 + 20,
        rotation: Math.random() * 360,
        iconIndex: Math.floor(Math.random() * icons.length),
        delay: Math.random() * -20, // Start mid-animation
        duration: Math.random() * 20 + 20
      });
    }
    setParticles(p);
  }, []);

  return (
    <div className="fixed inset-0 pointer-events-none overflow-hidden z-0 opacity-[0.03]">
      {particles.map((particle) => (
        <div
          key={particle.id}
          className="absolute text-primary animate-float-slow"
          style={{
            left: `${particle.x}%`,
            top: `${particle.y}%`,
            width: `${particle.size}px`,
            height: `${particle.size}px`,
            transform: `rotate(${particle.rotation}deg)`,
            animationDuration: `${particle.duration}s`,
            animationDelay: `${particle.delay}s`,
          }}
        >
          {icons[particle.iconIndex]}
        </div>
      ))}
    </div>
  );
}

