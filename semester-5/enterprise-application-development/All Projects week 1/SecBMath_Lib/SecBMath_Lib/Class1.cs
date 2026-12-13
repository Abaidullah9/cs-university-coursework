namespace SecBMath_Lib
{
    public class secbmath
    {

        public static int sum(params int[] ary)
        {
            int total = 0;
            foreach (int i in ary)
            {
                total += i;
            }
            return total;

        }

       

    }
}
