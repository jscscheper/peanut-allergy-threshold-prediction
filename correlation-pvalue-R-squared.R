data <- read.table('/commons/Themas/Thema11/VliegBoerstra/DennisMartijn/final_dataset.csv', sep = ",", header = TRUE)
library(ggplot2)
library(corrr)
food <- data[67:168]
length(food)

for (i in 1:ncol(food)) {
  correlation_foods <- cor(food, data$ThresholdCumupeanutprotein, method = "pearson")
  #anovas_food <- t.test(x = food, y = data$ThresholdCumupeanutprotein, paired = FALSE)
}
#summary(anovas_food$p.value)

