import Data.String (words)
import System.IO

calc_mass x = (x `div` 3) - 2

calc_mass_recursive x =
    let fuel = calc_mass x
     in if fuel <= 0
            then fuel
            else fuel + calc_mass_recursive fuel

part1 nums = sum $ map calc_mass nums

part2 nums = sum $ map calc_mass_recursive nums

main = do
    contents <- readFile "day1.txt"
    let nums = map read (words contents) :: [Int]
    putStrLn $
        "part 1: "
            ++ show (part1 nums)
            ++ "\n"
            ++ "part 2: "
            ++ show (part2 nums)
