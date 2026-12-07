CREATE TABLE `product_details` (
  `id` int NOT NULL AUTO_INCREMENT COMMENT 'FK product.id',
  `content` text CHARACTER SET utf8mb3 COLLATE utf8mb3_unicode_ci,
  `image_id` int DEFAULT NULL,
  `top_id` int DEFAULT NULL,
  `gallery_id` int DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=61470 DEFAULT CHARSET=utf8mb3 COLLATE=utf8mb3_unicode_ci;