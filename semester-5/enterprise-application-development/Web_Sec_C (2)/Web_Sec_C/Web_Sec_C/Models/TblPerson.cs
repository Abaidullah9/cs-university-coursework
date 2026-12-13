using System;
using System.Collections.Generic;

namespace Web_Sec_C.Models;

public partial class TblPerson
{
    public int PkId { get; set; }

    public string? Name { get; set; }

    public int? Age { get; set; }

    public int? Salary { get; set; }
}
