'use client';

import React from 'react';
import { motion } from 'framer-motion';

interface ArticleSectionProps {
  title?: string;
  children: React.ReactNode;
  delay?: number;
}

export default function ArticleSection({ title, children, delay = 0 }: ArticleSectionProps) {
  return (
    <motion.section 
      initial={{ opacity: 0, y: 30 }}
      whileInView={{ opacity: 1, y: 0 }}
      viewport={{ once: true, margin: "-10%" }}
      transition={{ duration: 1, delay, ease: [0.22, 1, 0.36, 1] }} // Sutil Apple-like ease
      className="mb-20 last:mb-0"
    >
      {title && (
        <h2 className="text-4xl md:text-5xl font-outfit font-black italic uppercase text-primary mb-8 tracking-tighter leading-none">
          {title}
        </h2>
      )}
      <div className="prose prose-invert prose-emerald max-w-none 
        prose-p:text-xl prose-p:leading-relaxed prose-p:text-slate-300 prose-p:font-medium
        prose-li:text-xl prose-li:text-slate-300 prose-li:font-medium">
        {children}
      </div>
    </motion.section>
  );
}

