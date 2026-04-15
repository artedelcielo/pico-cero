'use client';

import React, { useEffect, useState } from 'react';
import { motion } from 'framer-motion';

interface Particle {
  id: number;
  x: number;
  y: number;
  size: number;
  duration: number;
  delay: number;
}

export default function BioluminescentBackground() {
  const [particles, setParticles] = useState<Particle[]>([]);

  useEffect(() => {
    const p: Particle[] = [];
    for (let i = 0; i < 20; i++) {
      p.push({
        id: i,
        x: Math.random() * 100,
        y: Math.random() * 100,
        size: Math.random() * 4 + 2,
        duration: Math.random() * 20 + 10,
        delay: Math.random() * -20
      });
    }
    setParticles(p);
  }, []);

  return (
    <div className="fixed inset-0 pointer-events-none overflow-hidden z-[-10] bg-transparent">
      {/* Nebulosa de Energía Orgánica (Maestría Metabólica) */}
      <motion.div 
        animate={{ 
          scale: [1, 1.1, 1],
          rotate: [0, 5, 0],
          x: ['-5%', '5%', '-5%'],
          y: ['-5%', '5%', '-5%']
        }}
        transition={{ duration: 25, repeat: Infinity, ease: "linear" }}
        className="absolute -inset-[10%] opacity-20"
      >
        <div className="absolute top-[10%] left-[10%] w-[60%] h-[60%] rounded-full bg-primary/20 blur-[120px]" />
        <div className="absolute bottom-[20%] right-[10%] w-[50%] h-[50%] rounded-full bg-[#d4af37]/10 blur-[100px]" />
        <div className="absolute top-[40%] right-[30%] w-[40%] h-[40%] rounded-full bg-primary/10 blur-[90px]" />
      </motion.div>
      
      {/* Sistema de Partículas de Vitalidad Elevada */}
      {particles.map((particle) => (
        <motion.div
          key={particle.id}
          className="absolute rounded-full bg-primary/30 backdrop-blur-sm shadow-[0_0_20px_rgba(16,185,129,0.4)]"
          initial={{ x: `${particle.x}%`, y: `${particle.y}%`, opacity: 0 }}
          animate={{ 
            y: [`${particle.y}%`, `${particle.y - 15}%`, `${particle.y}%`],
            opacity: [0.1, 0.5, 0.1],
            scale: [1, 1.4, 1]
          }}
          transition={{ 
            duration: particle.duration,
            repeat: Infinity,
            delay: particle.delay,
            ease: "easeInOut"
          }}
          style={{
            width: `${particle.size}px`,
            height: `${particle.size}px`,
          }}
        />
      ))}

      {/* Textura de grano premium para acabado cinematográfico */}
      <div className="absolute inset-0 opacity-[0.04] mix-blend-overlay pointer-events-none bg-[url('https://grainy-gradients.vercel.app/noise.svg')]" />
    </div>
  );
}

