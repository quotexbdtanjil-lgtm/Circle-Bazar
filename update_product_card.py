import re

with open('app/src/main/java/com/example/MainActivity.kt', 'r') as f:
    content = f.read()

# Define the new ProductCard function
new_product_card = """@Composable
fun ProductCard(product: Product, modifier: Modifier = Modifier) {
    Card(
      modifier = modifier,
      colors = CardDefaults.cardColors(containerColor = Color.White),
      elevation = CardDefaults.cardElevation(defaultElevation = 0.dp),
      border = androidx.compose.foundation.BorderStroke(0.5.dp, Color(0xFFE0E0E0)),
      shape = RoundedCornerShape(12.dp)
    ) {
      Box(modifier = Modifier.fillMaxWidth().aspectRatio(1f).background(Color(0xFFF9F9F9))) {
        Image(
          painter = rememberAsyncImagePainter(product.imageUrl),
          contentDescription = product.title,
          modifier = Modifier.fillMaxSize(),
          contentScale = ContentScale.Crop
        )
        if (product.discount != null) {
          Box(
            modifier = Modifier
              .align(Alignment.TopStart)
              .clip(RoundedCornerShape(topStart = 12.dp, bottomEnd = 8.dp))
              .background(Color.Red)
              .padding(horizontal = 6.dp, vertical = 2.dp)
          ) {
            Text(
              text = "-${product.discount}%",
              color = Color.White,
              fontSize = 10.sp,
              fontWeight = FontWeight.Bold
            )
          }
        }
      }
      Column(
        modifier = Modifier.fillMaxWidth().padding(8.dp)
      ) {
        Spacer(modifier = Modifier.height(8.dp))
        Row(verticalAlignment = Alignment.Top, modifier = Modifier.fillMaxWidth()) {
            if (product.isCircleDeal) {
                CircleDealsBadge()
                Spacer(modifier = Modifier.width(4.dp))
            }
            Text(
              product.title,
              style = MaterialTheme.typography.bodyMedium,
              maxLines = 2,
              overflow = TextOverflow.Ellipsis,
              color = Color.Black,
              modifier = Modifier.weight(1f)
            )
        }
        Spacer(modifier = Modifier.height(4.dp))
        Row(verticalAlignment = Alignment.CenterVertically) {
          Text(
            "৳ ${product.price.toInt()}",
            style = MaterialTheme.typography.titleMedium,
            color = Color(0xFF4CAF50),
            fontWeight = FontWeight.Bold
          )
          if (product.oldPrice != null) {
            Spacer(modifier = Modifier.width(6.dp))
            Text(
              "৳ ${product.oldPrice.toInt()}",
              style = MaterialTheme.typography.bodySmall,
              color = Color.Gray,
              textDecoration = TextDecoration.LineThrough
            )
          }
        }
        
        if (product.isCircleDeal) {
            Spacer(modifier = Modifier.height(8.dp))
            val left = product.stock
            val total = product.maxStock
            val progress = left.toFloat() / total.toFloat()
            Box(
                modifier = Modifier
                    .fillMaxWidth()
                    .height(14.dp)
                    .clip(RoundedCornerShape(7.dp))
                    .background(Color(0xFFFFE0E0))
            ) {
                Box(
                    modifier = Modifier
                        .fillMaxWidth(progress)
                        .fillMaxHeight()
                        .clip(RoundedCornerShape(7.dp))
                        .background(Color(0xFFFF4848))
                )
                Text(
                    text = "Only $left left",
                    color = Color.White,
                    fontSize = 9.sp,
                    fontWeight = FontWeight.Bold,
                    modifier = Modifier.align(Alignment.Center)
                )
            }
            Spacer(modifier = Modifier.height(8.dp))
        } else {
            Spacer(modifier = Modifier.height(8.dp))
        }

        Row(verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.SpaceBetween, modifier = Modifier.fillMaxWidth()) {
          if (!product.isCircleDeal) {
              Row(verticalAlignment = Alignment.CenterVertically, modifier = Modifier.weight(1f)) {
                Icon(Icons.Filled.Star, contentDescription = "Rating", tint = Color(0xFFFFC107), modifier = Modifier.size(14.dp))
                Spacer(modifier = Modifier.width(2.dp))
                Text("${product.rating}", fontSize = 11.sp, color = Color.Black, fontWeight = FontWeight.Medium)
                Spacer(modifier = Modifier.width(2.dp))
                Text("(${product.soldCount})", fontSize = 10.sp, color = Color.Gray, maxLines = 1, overflow = TextOverflow.Ellipsis)
                Spacer(modifier = Modifier.width(2.dp))
                Text("|", fontSize = 10.sp, color = Color.LightGray)
                Spacer(modifier = Modifier.width(2.dp))
                Text("Sold ${if(product.soldCount >= 1000) f"{product.soldCount/1000.0}k+".replace(".0k+", "k+") else f"{product.soldCount}+"}", fontSize = 10.sp, color = Color.Gray, maxLines = 1, overflow = TextOverflow.Ellipsis)
              }
          } else {
              Spacer(modifier = Modifier.weight(1f))
          }
          Spacer(modifier = Modifier.width(4.dp))
          Box(
            modifier = Modifier
              .size(28.dp)
              .clip(RoundedCornerShape(8.dp))
              .background(Color(0xFF4CAF50))
              .clickable { },
            contentAlignment = Alignment.Center
          ) {
            Icon(Icons.Outlined.ShoppingCart, contentDescription = "Add to Cart", tint = Color.White, modifier = Modifier.size(16.dp))
          }
        }
      }
    }
}"""

# Fix f-string syntax for Python vs Kotlin string interpolation since f-string above is Python.
# Actually, the string above uses `f"..."` for Kotlin. We need to write proper Kotlin string interpolation.
# The original code had: "Sold ${if(product.soldCount >= 1000) "${product.soldCount/1000.0}k+".replace(".0k+", "k+") else "${product.soldCount}+"}"

new_product_card = new_product_card.replace('f"{product.soldCount/1000.0}k+"', '"${product.soldCount/1000.0}k+"')
new_product_card = new_product_card.replace('f"{product.soldCount}+"', '"${product.soldCount}+"')

# Now replace in file using regex. Find the whole ProductCard function.
pattern = r'@Composable\nfun ProductCard\(product: Product, modifier: Modifier = Modifier\) \{.*?(?=\n@Composable\nfun |$)'
# Wait, this regex might be tricky if there's no next composable or it's at the end.
# A better way is to find from `@Composable\nfun ProductCard` to the next function.
pass
