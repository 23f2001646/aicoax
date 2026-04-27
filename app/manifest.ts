import { MetadataRoute } from 'next'
 
export default function manifest(): MetadataRoute.Manifest {
  return {
    name: 'Reflect Mental Health Companion',
    short_name: 'Reflect',
    description: 'Evidence-based mental health support, psychoeducation, and behavioral change tools — powered by AI, guided by ethics.',
    start_url: '/',
    display: 'standalone',
    background_color: '#020617',
    theme_color: '#0f172a',
    icons: [
      {
        src: '/favicon.ico',
        sizes: 'any',
        type: 'image/x-icon',
      },
    ],
  }
}
