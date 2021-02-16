library(haven)

setwd("")

dataset = read_sav("")

View(dataset)

na_count = sapply(dataset, function(y) sum(length(which(is.na(y)))))

na_count
