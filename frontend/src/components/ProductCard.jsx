import React from 'react'
import { motion } from 'framer-motion'
import { Star, ExternalLink } from 'lucide-react'

const ProductCard = ({ product }) => {
  const {
    title,
    image,
    price,
    rating = 0,
    reviews = 0,
    link,
    features = []
  } = product

  // Render star rating
  const renderStars = () => {
    const stars = []
    const fullStars = Math.floor(rating)
    const hasHalfStar = rating % 1 >= 0.5

    for (let i = 0; i < 5; i++) {
      if (i < fullStars) {
        stars.push(<Star key={i} className="w-4 h-4 fill-yellow-400 text-yellow-400" />)
      } else if (i === fullStars && hasHalfStar) {
        stars.push(<Star key={i} className="w-4 h-4 fill-yellow-400/50 text-yellow-400" />)
      } else {
        stars.push(<Star key={i} className="w-4 h-4 text-gray-600" />)
      }
    }
    return stars
  }

  return (
    <motion.div
      whileHover={{ y: -5, scale: 1.02 }}
      className="glass rounded-2xl overflow-hidden group"
    >
      {/* Product Image */}
      <div className="relative h-48 bg-obsidian-800 overflow-hidden">
        {image ? (
          <img
            src={image}
            alt={title}
            className="w-full h-full object-contain p-4 group-hover:scale-110 transition-transform duration-300"
          />
        ) : (
          <div className="w-full h-full flex items-center justify-center text-gray-600">
            <span className="text-4xl">🛍️</span>
          </div>
        )}
      </div>

      {/* Product Details */}
      <div className="p-4">
        {/* Title */}
        <h3 className="font-semibold text-white mb-2 line-clamp-2 h-12">
          {title}
        </h3>

        {/* Rating */}
        <div className="flex items-center gap-2 mb-3">
          <div className="flex gap-0.5">
            {renderStars()}
          </div>
          <span className="text-sm text-gray-400">
            {rating.toFixed(1)} ({reviews.toLocaleString()})
          </span>
        </div>

        {/* Features */}
        {features.length > 0 && (
          <ul className="text-xs text-gray-400 space-y-1 mb-3">
            {features.slice(0, 3).map((feature, idx) => (
              <li key={idx} className="line-clamp-1">• {feature}</li>
            ))}
          </ul>
        )}

        {/* Price */}
        <div className="mb-4">
          <span className="text-2xl font-bold text-green-400">
            ${typeof price === 'number' ? price.toFixed(2) : price}
          </span>
        </div>

        {/* Buy Button */}
        <motion.a
          whileHover={{ scale: 1.05 }}
          whileTap={{ scale: 0.95 }}
          href={link}
          target="_blank"
          rel="noopener noreferrer"
          className="block w-full bg-gradient-to-r from-deep-violet-600 to-blue-600 
                   text-white font-semibold py-3 rounded-xl text-center
                   neon-glow-purple hover:neon-glow-blue transition-all
                   flex items-center justify-center gap-2"
        >
          Buy Now on Amazon
          <ExternalLink className="w-4 h-4" />
        </motion.a>
      </div>
    </motion.div>
  )
}

export default ProductCard
